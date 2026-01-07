import os
from pymongo import MongoClient

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Tüm blog postlarına affiliate_links alanı ekle (boş olarak)
result = db.blog_posts.update_many(
    {},
    {"$set": {
        "affiliate_links": {
            "amazon": None,
            "sephora": None,
            "ulta": None,
            "trendyol": None,
            "hepsiburada": None
        }
    }}
)

print(f"✅ {result.modified_count} içeriğe affiliate link yapısı eklendi")
print("\nAffiliate link alanları:")
print("  - Amazon Associates")
print("  - Sephora Affiliate")
print("  - Ulta Beauty")
print("  - Trendyol Partner")
print("  - Hepsiburada Affiliate")
