import os
from pymongo import MongoClient

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Makyaj ürünleri için uygun görseller
makeup_images = {
    "Charlotte Tilbury": "https://images.unsplash.com/photo-1586495777744-4413f21062fa",  # Lipstick
    "Rare Beauty": "https://images.unsplash.com/photo-1596704017254-9b121068ec31",  # Blush/Liquid makeup
    "Maybelline": "https://images.unsplash.com/photo-1631214524020-7e18db9a8f92",  # Mascara
    "Fenty Beauty": "https://images.unsplash.com/photo-1522338242992-e1a54906a8da",  # Foundation bottles
    "NYX": "https://images.unsplash.com/photo-1583241800698-7449f5dc94bd"  # Eyeliner
}

# Tüm makyaj içeriklerini al
makeup_posts = list(db.blog_posts.find({"category": "makeup"}, {"_id": 0}))

for post in makeup_posts:
    title = post['title']['tr']
    new_image = None
    
    # Başlıkta hangi marka varsa ona göre görsel seç
    for brand, image_url in makeup_images.items():
        if brand in title:
            new_image = image_url
            break
    
    if new_image:
        db.blog_posts.update_one(
            {"post_id": post["post_id"]},
            {"$set": {"image_url": new_image}}
        )
        print(f"✅ {title[:60]} -> Görsel güncellendi")
    else:
        print(f"⚠️  {title[:60]} -> Görsel bulunamadı")

print("\n✅ Makyaj görselleri güncellendi!")
