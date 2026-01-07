import os
from pymongo import MongoClient
from datetime import datetime, timezone
import uuid

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

admin_user = db.users.find_one({"role": "admin"}, {"_id": 0})
admin_user_id = admin_user["user_id"]

# İş hayatı içeriğini bul ve sil
business_post = db.blog_posts.find_one({
    "category": "gifts_men",
    "title.tr": {"$regex": "İş Hayatında"}
}, {"_id": 0})

if business_post:
    db.blog_posts.delete_one({"post_id": business_post["post_id"]})
    print(f"✅ Silindi: {business_post['title']['tr']}")

# Yeni gamer içeriği ekle
gamer_post = {
    "post_id": f"post_{uuid.uuid4().hex[:12]}",
    "title": {
        "tr": "PC Oyunu Seven Gamerlar İçin En İyi 5 Hediye",
        "en": "Top 5 Gifts for PC Gaming Enthusiasts",
        "de": "Die besten 5 Geschenke für PC-Gaming-Enthusiasten",
        "ar": "أفضل 5 هدايا لعشاق ألعاب الكمبيوتر"
    },
    "content": {
        "tr": "Oyun oynamayı seven erkekler için gaming deneyimini üst seviyeye taşıyacak hediyeler:\n\n**1. Mekanik Gaming Klavye (₺800-3000)**\nRazer, Logitech G, Corsair gibi markaların RGB ışıklandırmalı mekanik klavyeleri, oyun performansını artırır. Cherry MX anahtarlı modeller en popüler seçenek. Makro tuşları ve özelleştirilebilir aydınlatma ile oyun deneyimini kişiselleştirebilir.\n\n**2. Gaming Mouse ve Mouse Pad (₺500-2000)**\nYüksek DPI değerli, hassas sensörlü gaming mouse'lar FPS ve MOBA oyunları için kritik. Logitech G Pro, Razer DeathAdder veya SteelSeries Rival gibi modeller profesyonel oyuncuların tercihi. RGB ışıklı geniş mouse pad ile kombo yapın.\n\n**3. Gaming Kulaklık (₺600-2500)**\nSurround ses teknolojisi, gürültü engelleme ve kaliteli mikrofon özellikleri sunan kulaklıklar. HyperX Cloud, SteelSeries Arctis veya Razer BlackShark serileri rahat kullanım ve üstün ses kalitesi sunuyor.\n\n**4. Yüksek Yenileme Hızlı Monitör (₺2500-8000)**\n144Hz veya 240Hz yenileme hızlı, 1ms tepki süreli gaming monitörler, rekabetçi oyuncularda fark yaratır. 27 inç 1440p veya 24 inç 1080p çözünürlük ideal boyutlar.\n\n**5. RGB Şerit LED ve Masaüstü Organizeri (₺300-1000)**\nGaming setup'ını tamamlayan RGB ışık şeritleri, kablo yönetim sistemleri ve kulaklık standları. Philips Hue veya Nanoleaf gibi akıllı aydınlatmalar atmosfer yaratır.",
        "en": "Gifts that will take the gaming experience to the next level for men who love gaming.",
        "de": "Geschenke, die das Spielerlebnis für Männer, die gerne spielen, auf die nächste Stufe heben.",
        "ar": "هدايا ترفع تجربة الألعاب إلى المستوى التالي للرجال الذين يحبون الألعاب"
    },
    "excerpt": {
        "tr": "Mekanik klavyeden gaming monitöre oyunculara özel teknolojik hediyeler",
        "en": "Tech gifts for gamers from mechanical keyboards to gaming monitors",
        "de": "Tech-Geschenke für Gamer von mechanischen Tastaturen bis Gaming-Monitoren",
        "ar": "هدايا تقنية للاعبين من لوحات المفاتيح الميكانيكية إلى شاشات الألعاب"
    },
    "category": "gifts_men",
    "image_url": "https://images.unsplash.com/photo-1538481199705-c710c4e965fc",
    "author_id": admin_user_id,
    "author_name": "Pick & Care Editör",
    "rating": 4.8,
    "tags": ["hediye", "erkek", "gaming", "oyun", "teknoloji"],
    "created_at": datetime.now(timezone.utc).isoformat(),
    "updated_at": datetime.now(timezone.utc).isoformat()
}

db.blog_posts.insert_one(gamer_post)
print(f"✅ Eklendi: {gamer_post['title']['tr']}")

print(f"\nToplam erkek hediye içeriği: {db.blog_posts.count_documents({'category': 'gifts_men'})}")
