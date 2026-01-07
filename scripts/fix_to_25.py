import os
from pymongo import MongoClient

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Makyaj kategorisinden son 3'ü sil (en yeni eklenenleri)
makeup_posts = list(db.blog_posts.find({"category": "makeup"}, {"_id": 0}).sort("created_at", -1))
if len(makeup_posts) > 5:
    to_delete = makeup_posts[:3]
    for post in to_delete:
        db.blog_posts.delete_one({"post_id": post["post_id"]})
        print(f"Silindi (Makyaj): {post['title']['tr']}")

# Kitap kategorisinden son 3'ü sil (en yeni eklenenleri)
book_posts = list(db.blog_posts.find({"category": "books"}, {"_id": 0}).sort("created_at", -1))
if len(book_posts) > 5:
    to_delete = book_posts[:3]
    for post in to_delete:
        db.blog_posts.delete_one({"post_id": post["post_id"]})
        print(f"Silindi (Kitap): {post['title']['tr']}")

print("\n✅ Düzeltme tamamlandı!")
print(f"Toplam post sayısı: {db.blog_posts.count_documents({})}")
for category in ["makeup", "skincare", "gifts_women", "gifts_men", "books"]:
    count = db.blog_posts.count_documents({"category": category})
    print(f"  - {category}: {count} posts")
