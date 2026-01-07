import os
from pymongo import MongoClient

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Tüm hediye kategorilerini güncelle
gift_posts = db.blog_posts.find({"category": {"$in": ["gifts_women", "gifts_men"]}}, {"_id": 0})

for post in gift_posts:
    # İçeriği güncelle - madde işaretlerini daha belirgin yap
    content = post['content']['tr']
    
    # ** ile başlayan başlıkları bul ve öncesine \n\n ekle
    import re
    # **1. veya **2. gibi başlıklar için
    content = re.sub(r'\n\n\*\*(\d+\.)', r'\n\n---\n\n**\1', content)
    
    # Güncelle
    db.blog_posts.update_one(
        {"post_id": post["post_id"]},
        {"$set": {"content.tr": content}}
    )
    print(f"✅ Güncellendi: {post['title']['tr'][:60]}")

print("\n✅ Hediye içerikleri formatlandı!")
