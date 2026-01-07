from fastapi import FastAPI, APIRouter, HTTPException, Cookie, Response, Header
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional
import uuid
from datetime import datetime, timezone, timedelta
import httpx
from passlib.context import CryptContext

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

app = FastAPI()
api_router = APIRouter(prefix="/api")

# ============= Models =============
class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    user_id: str
    email: str
    name: str
    picture: Optional[str] = None
    role: str = "user"
    created_at: str

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    name: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class AffiliateLinks(BaseModel):
    amazon: Optional[str] = None
    sephora: Optional[str] = None
    ulta: Optional[str] = None
    trendyol: Optional[str] = None
    hepsiburada: Optional[str] = None

class BlogPost(BaseModel):
    model_config = ConfigDict(extra="ignore")
    post_id: str
    title: dict
    content: dict
    excerpt: dict
    category: str
    image_url: str
    author_id: str
    author_name: str
    pros: Optional[dict] = None
    cons: Optional[dict] = None
    rating: Optional[float] = None
    tags: List[str] = []
    affiliate_links: Optional[AffiliateLinks] = None
    created_at: str
    updated_at: str

class BlogPostCreate(BaseModel):
    title: dict
    content: dict
    excerpt: dict
    category: str
    image_url: str
    pros: Optional[dict] = None
    cons: Optional[dict] = None
    rating: Optional[float] = None
    tags: List[str] = []
    affiliate_links: Optional[dict] = None

class Review(BaseModel):
    model_config = ConfigDict(extra="ignore")
    review_id: str
    post_id: str
    user_id: str
    user_name: str
    rating: int
    comment: str
    created_at: str

class ReviewCreate(BaseModel):
    post_id: str
    rating: int
    comment: str

class Favorite(BaseModel):
    model_config = ConfigDict(extra="ignore")
    favorite_id: str
    user_id: str
    post_id: str
    created_at: str

# ============= Auth Helper =============
async def get_current_user(authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)) -> User:
    token = session_token or (authorization.replace("Bearer ", "") if authorization else None)
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    session_doc = await db.user_sessions.find_one({"session_token": token}, {"_id": 0})
    if not session_doc:
        raise HTTPException(status_code=401, detail="Invalid session")
    
    expires_at = session_doc["expires_at"]
    if isinstance(expires_at, str):
        expires_at = datetime.fromisoformat(expires_at)
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Session expired")
    
    user_doc = await db.users.find_one({"user_id": session_doc["user_id"]}, {"_id": 0})
    if not user_doc:
        raise HTTPException(status_code=401, detail="User not found")
    
    return User(**user_doc)

async def get_admin_user(authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)) -> User:
    user = await get_current_user(authorization, session_token)
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

# ============= Auth Endpoints =============
@api_router.post("/auth/register")
async def register(data: RegisterRequest):
    existing = await db.users.find_one({"email": data.email}, {"_id": 0})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user_id = f"user_{uuid.uuid4().hex[:12]}"
    hashed_password = pwd_context.hash(data.password)
    
    user_doc = {
        "user_id": user_id,
        "email": data.email,
        "name": data.name,
        "password_hash": hashed_password,
        "role": "user",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.users.insert_one(user_doc)
    
    session_token = f"session_{uuid.uuid4().hex}"
    session_doc = {
        "session_token": session_token,
        "user_id": user_id,
        "expires_at": datetime.now(timezone.utc) + timedelta(days=7),
        "created_at": datetime.now(timezone.utc)
    }
    await db.user_sessions.insert_one(session_doc)
    
    response = JSONResponse(content={"message": "Registration successful", "user": {"user_id": user_id, "email": data.email, "name": data.name}})
    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        secure=True,
        samesite="none",
        path="/",
        max_age=7*24*60*60
    )
    return response

@api_router.post("/auth/login")
async def login(data: LoginRequest):
    user_doc = await db.users.find_one({"email": data.email}, {"_id": 0})
    if not user_doc or not pwd_context.verify(data.password, user_doc.get("password_hash", "")):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    session_token = f"session_{uuid.uuid4().hex}"
    session_doc = {
        "session_token": session_token,
        "user_id": user_doc["user_id"],
        "expires_at": datetime.now(timezone.utc) + timedelta(days=7),
        "created_at": datetime.now(timezone.utc)
    }
    await db.user_sessions.insert_one(session_doc)
    
    user_data = {"user_id": user_doc["user_id"], "email": user_doc["email"], "name": user_doc["name"], "role": user_doc.get("role", "user")}
    response = JSONResponse(content={"message": "Login successful", "user": user_data})
    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        secure=True,
        samesite="none",
        path="/",
        max_age=7*24*60*60
    )
    return response

@api_router.post("/auth/google")
async def google_auth(session_id: str = Header(..., alias="X-Session-ID")):
    # REMINDER: DO NOT HARDCODE THE URL, OR ADD ANY FALLBACKS OR REDIRECT URLS, THIS BREAKS THE AUTH
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://demobackend.emergentagent.com/auth/v1/env/oauth/session-data",
            headers={"X-Session-ID": session_id}
        )
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Invalid session_id")
        
        oauth_data = response.json()
    
    user_doc = await db.users.find_one({"email": oauth_data["email"]}, {"_id": 0})
    if user_doc:
        user_id = user_doc["user_id"]
    else:
        user_id = f"user_{uuid.uuid4().hex[:12]}"
        user_doc = {
            "user_id": user_id,
            "email": oauth_data["email"],
            "name": oauth_data["name"],
            "picture": oauth_data.get("picture"),
            "role": "user",
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.users.insert_one(user_doc)
    
    session_token = oauth_data["session_token"]
    session_doc = {
        "session_token": session_token,
        "user_id": user_id,
        "expires_at": datetime.now(timezone.utc) + timedelta(days=7),
        "created_at": datetime.now(timezone.utc)
    }
    await db.user_sessions.insert_one(session_doc)
    
    user_data = {"user_id": user_id, "email": oauth_data["email"], "name": oauth_data["name"], "picture": oauth_data.get("picture"), "role": user_doc.get("role", "user")}
    response = JSONResponse(content={"user": user_data})
    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        secure=True,
        samesite="none",
        path="/",
        max_age=7*24*60*60
    )
    return response

@api_router.get("/auth/me")
async def get_me(authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(authorization, session_token)
    return user

@api_router.post("/auth/logout")
async def logout(authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    token = session_token or (authorization.replace("Bearer ", "") if authorization else None)
    if token:
        await db.user_sessions.delete_one({"session_token": token})
    
    response = JSONResponse(content={"message": "Logged out"})
    response.delete_cookie(key="session_token", path="/")
    return response

# ============= Blog Endpoints =============
@api_router.get("/posts", response_model=List[BlogPost])
async def get_posts(category: Optional[str] = None, limit: int = 50):
    query = {"category": category} if category else {}
    posts = await db.blog_posts.find(query, {"_id": 0}).sort("created_at", -1).limit(limit).to_list(limit)
    return posts

@api_router.get("/posts/{post_id}", response_model=BlogPost)
async def get_post(post_id: str):
    post = await db.blog_posts.find_one({"post_id": post_id}, {"_id": 0})
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

# ============= Review Endpoints =============
@api_router.get("/posts/{post_id}/reviews", response_model=List[Review])
async def get_reviews(post_id: str):
    reviews = await db.reviews.find({"post_id": post_id}, {"_id": 0}).sort("created_at", -1).to_list(100)
    return reviews

@api_router.post("/reviews", response_model=Review)
async def create_review(data: ReviewCreate, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(authorization, session_token)
    
    review_id = f"review_{uuid.uuid4().hex[:12]}"
    review_doc = {
        "review_id": review_id,
        "post_id": data.post_id,
        "user_id": user.user_id,
        "user_name": user.name,
        "rating": data.rating,
        "comment": data.comment,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.reviews.insert_one(review_doc)
    return Review(**review_doc)

@api_router.delete("/reviews/{review_id}")
async def delete_review(review_id: str, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(authorization, session_token)
    
    review = await db.reviews.find_one({"review_id": review_id}, {"_id": 0})
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    if review["user_id"] != user.user_id and user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    
    await db.reviews.delete_one({"review_id": review_id})
    return {"message": "Review deleted"}

# ============= Favorites Endpoints =============
@api_router.get("/favorites", response_model=List[Favorite])
async def get_favorites(authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(authorization, session_token)
    favorites = await db.favorites.find({"user_id": user.user_id}, {"_id": 0}).sort("created_at", -1).to_list(100)
    return favorites

@api_router.post("/favorites", response_model=Favorite)
async def add_favorite(post_id: str, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(authorization, session_token)
    
    existing = await db.favorites.find_one({"user_id": user.user_id, "post_id": post_id}, {"_id": 0})
    if existing:
        return Favorite(**existing)
    
    favorite_id = f"fav_{uuid.uuid4().hex[:12]}"
    favorite_doc = {
        "favorite_id": favorite_id,
        "user_id": user.user_id,
        "post_id": post_id,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.favorites.insert_one(favorite_doc)
    return Favorite(**favorite_doc)

@api_router.delete("/favorites/{post_id}")
async def remove_favorite(post_id: str, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(authorization, session_token)
    await db.favorites.delete_one({"user_id": user.user_id, "post_id": post_id})
    return {"message": "Favorite removed"}

# ============= Admin Endpoints =============
@api_router.post("/admin/posts", response_model=BlogPost)
async def create_post(data: BlogPostCreate, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_admin_user(authorization, session_token)
    
    post_id = f"post_{uuid.uuid4().hex[:12]}"
    now = datetime.now(timezone.utc).isoformat()
    post_doc = {
        "post_id": post_id,
        "author_id": user.user_id,
        "author_name": user.name,
        "created_at": now,
        "updated_at": now,
        **data.model_dump()
    }
    await db.blog_posts.insert_one(post_doc)
    return BlogPost(**post_doc)

@api_router.put("/admin/posts/{post_id}", response_model=BlogPost)
async def update_post(post_id: str, data: BlogPostCreate, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_admin_user(authorization, session_token)
    
    existing = await db.blog_posts.find_one({"post_id": post_id}, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Post not found")
    
    update_doc = {
        **data.model_dump(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    await db.blog_posts.update_one({"post_id": post_id}, {"$set": update_doc})
    
    updated = await db.blog_posts.find_one({"post_id": post_id}, {"_id": 0})
    return BlogPost(**updated)

@api_router.delete("/admin/posts/{post_id}")
async def delete_post(post_id: str, authorization: Optional[str] = Header(None), session_token: Optional[str] = Cookie(None)):
    user = await get_admin_user(authorization, session_token)
    
    result = await db.blog_posts.delete_one({"post_id": post_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Post not found")
    
    await db.reviews.delete_many({"post_id": post_id})
    await db.favorites.delete_many({"post_id": post_id})
    return {"message": "Post deleted"}

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()