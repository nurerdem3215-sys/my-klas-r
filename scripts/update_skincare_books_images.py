import os
from pymongo import MongoClient

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Cilt bakımı ürünleri için görseller
skincare_images = {
    "La Roche-Posay": "https://images.unsplash.com/photo-1620916566398-39f1143ab7be",
    "CeraVe": "https://images.unsplash.com/photo-1556229010-6c3f2c9ca5f8",
    "The Ordinary": "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b",
    "Bioderma": "https://images.unsplash.com/photo-1570554886111-e80fcca6a029",
    "Neutrogena": "https://images.unsplash.com/photo-1556228578-8c89e6adf883"
}

# Kitaplar için görseller - her kitaba özgü
book_images = {
    "Kürk Mantolu Madonna": "https://images.unsplash.com/photo-1516979187457-637abb4f9353",  # Romantic book
    "Yaşamak": "https://images.unsplash.com/photo-1519682337058-a94d519337bc",  # Classic literature
    "Şeker Portakalı": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570",  # Emotional book
    "1984": "https://images.unsplash.com/photo-1495446815901-a7297e633e8d",  # Dystopian classic
    "Baba Oğul": "https://images.unsplash.com/photo-1544947950-fa07a98d237f"  # Spiritual book (Simyacı)
}

print("=== CİLT BAKIMI GÖRSELLERİ ===")
skincare_posts = list(db.blog_posts.find({"category": "skincare"}, {"_id": 0}))

for post in skincare_posts:
    title = post['title']['tr']
    new_image = None
    
    for brand, image_url in skincare_images.items():
        if brand in title:
            new_image = image_url
            break
    
    if new_image:
        db.blog_posts.update_one(
            {"post_id": post["post_id"]},
            {"$set": {"image_url": new_image}}
        )
        print(f"✅ {title[:55]} -> Güncellendi")
    else:
        print(f"⚠️  {title[:55]} -> Bulunamadı")

print("\n=== KİTAP GÖRSELLERİ ===")
book_posts = list(db.blog_posts.find({"category": "books"}, {"_id": 0}))

for post in book_posts:
    title = post['title']['tr']
    new_image = None
    
    for book_name, image_url in book_images.items():
        if book_name in title:
            new_image = image_url
            break
    
    if new_image:
        db.blog_posts.update_one(
            {"post_id": post["post_id"]},
            {"$set": {"image_url": new_image}}
        )
        print(f"✅ {title[:55]} -> Güncellendi")
    else:
        print(f"⚠️  {title[:55]} -> Bulunamadı")

print("\n✅ Tüm görseller güncellendi!")
