import os
import sys
from pymongo import MongoClient
from datetime import datetime, timezone
import uuid

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

admin_user = db.users.find_one({"role": "admin"}, {"_id": 0})
admin_user_id = admin_user["user_id"]

gift_posts = [
    # HEDİYE KADIN - 4
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Anneler Günü ve Doğum Günleri İçin Duygusal Hediyeler",
            "en": "Emotional Gifts for Mother's Day and Birthdays",
            "de": "Emotionale Geschenke für Muttertag und Geburtstage",
            "ar": "هدايا عاطفية لعيد الأم وأعياد الميلاد"
        },
        "content": {
            "tr": "Anneniz veya sevdikleriniz için duygusal değer taşıyan özel hediyeler:\n\n**1. Fotoğraf Albümü ve Hatıra Defteri (₺200-600)**\nEl yapımı fotoğraf albümleri veya özel notlarınızı yazabileceğiniz hatıra defterleri, duygusal değeri yüksek hediyeler. Kişiselleştirilmiş kapak tasarımları ile daha özel hale getirebilirsiniz.\n\n**2. Aile Ağacı Tablosu (₺400-1200)**\nAile bireylerinin fotoğraflarıyla hazırlanmış özel tablolar, duvarda asılı duran anlamlı bir hatıra. Ahşap veya metal çerçeve seçenekleri mevcut.\n\n**3. İsimli veya Mesajlı Mücevher Kutusu (₺300-800)**\nİçine özel bir not veya fotoğraf koyabileceğiniz, üzerine isim kazınmış ahşap veya deri mücevher kutuları.\n\n**4. Kişiye Özel Parfüm (₺500-2000)**\nÖzel parfümerilerden alınacak kişiye özel hazırlanmış parfümler, eşsiz bir hediye. Koku profili sevdiğiniz kişiye göre özelleştirilir.\n\n**5. Deneyim Hediyesi (₺500-3000)**\nYemek kursu, seramik atölyesi veya ressam eşliğinde boyama dersi gibi deneyimler, unutulmaz anılar yaratır.",
            "en": "Special gifts with emotional value for your mother or loved ones.",
            "de": "Besondere Geschenke mit emotionalem Wert für Ihre Mutter oder geliebte Menschen.",
            "ar": "هدايا خاصة ذات قيمة عاطفية لوالدتك أو أحبائك"
        },
        "excerpt": {
            "tr": "Hatıra defterinden deneyim hediyesine duygusal seçenekler",
            "en": "Emotional options from memory books to experience gifts",
            "de": "Emotionale Optionen von Erinnerungsbüchern bis zu Erlebnisgeschenken",
            "ar": "خيارات عاطفية من كتب الذكريات إلى هدايا التجربة"
        },
        "category": "gifts_women",
        "image_url": "https://images.unsplash.com/photo-1513885535751-8b9238bd345a",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.9,
        "tags": ["hediye", "kadın", "anneler günü", "duygusal"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE KADIN - 5
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Ev Dekorasyonu Seven Kadınlar İçin Şık Hediyeler",
            "en": "Stylish Gifts for Women Who Love Home Decoration",
            "de": "Stilvolle Geschenke für Frauen, die Heimdekoration lieben",
            "ar": "هدايا أنيقة للنساء اللواتي يحببن ديكور المنزل"
        },
        "content": {
            "tr": "Evini güzelleştirmeyi seven kadınlar için estetik ve fonksiyonel hediyeler:\n\n**1. Dekoratif Mumlar ve Mum Standları (₺300-1000)**\nEl yapımı kokulu mumlar, minimal tasarımlı cam veya seramik standlarla birlikte şık bir hediye. Jo Malone, Diptyque gibi lüks markaları tercih edebilirsiniz.\n\n**2. Duvar Saati veya Ayna (₺400-1500)**\nMinimal ve modern tasarımlı duvar saatleri veya dekoratif aynalar, her eve uyum sağlar. Geometrik şekiller ve metal detaylar tercih edilebilir.\n\n**3. Premium Yastık ve Battaniye Seti (₺500-1800)**\nKadife, keten veya yün yastıklar ve battaniyeler, hem konfor hem de estetik sunar. Nötr renkler her dekorasyona uyar.\n\n**4. Saksı ve İç Mekan Bitkileri (₺200-800)**\nMonstera, Ficus veya sukulent gibi bakımı kolay bitkiler, şık seramik saksılarla birlikte ideal hediye.\n\n**5. Dekoratif Tepsi ve Servis Setleri (₺300-1200)**\nMermer, ahşap veya metal tepsiler, ev dekorasyonunu tamamlayan fonksiyonel aksesuarlar.",
            "en": "Aesthetic and functional gifts for women who love beautifying their homes.",
            "de": "Ästhetische und funktionale Geschenke für Frauen, die ihr Zuhause verschönern.",
            "ar": "هدايا جمالية ووظيفية للنساء اللواتي يحببن تجميل منازلهن"
        },
        "excerpt": {
            "tr": "Dekoratif mumlardan bitkilere ev için şık aksesuarlar",
            "en": "Stylish accessories for home from decorative candles to plants",
            "de": "Stilvolle Accessoires für Zuhause",
            "ar": "إكسسوارات أنيقة للمنزل"
        },
        "category": "gifts_women",
        "image_url": "https://images.unsplash.com/photo-1513694203232-719a280e022f",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.5,
        "tags": ["hediye", "kadın", "ev dekorasyon", "aksesuar"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE ERKEK - 4
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Spor ve Fitness Sever Erkekler İçin Motivasyon Hediyeler",
            "en": "Motivational Gifts for Men Who Love Sports and Fitness",
            "de": "Motivierende Geschenke für sportbegeisterte Männer",
            "ar": "هدايا تحفيزية للرجال الذين يحبون الرياضة واللياقة"
        },
        "content": {
            "tr": "Aktif yaşam tarzını benimseyen erkekler için motivasyon artırıcı hediyeler:\n\n**1. Bluetooth Hoparlör (Su Geçirmez) (₺400-1500)**\nJBL, Sony veya Bose gibi markaların su geçirmez hoparlörleri, spor salonunda veya açık havada müzik dinlemek için ideal.\n\n**2. Protein Shaker ve Supplement Organizeri (₺200-600)**\nBlenderBottle gibi kaliteli shakerlar ve takviye edici organize kutular, spor yapan erkekler için pratik hediyeler.\n\n**3. Kompresyon Kıyafetleri (₺300-1200)**\nNike, Under Armour gibi markaların performans artırıcı kompresyon tişört ve taytları, spor performansını destekler.\n\n**4. Foam Roller ve Masaj Topu (₺250-800)**\nKas gevşetme ve toparlanma için foam roller setleri, sporcuların vazgeçilmezi.\n\n**5. Dijital Tartı ve Vücut Analiz Cihazı (₺300-1000)**\nXiaomi, Tanita gibi markaların akıllı tartıları, vücut yağ oranı ve kas kütlesi gibi detaylı bilgiler sunuyor.",
            "en": "Motivation-boosting gifts for men who embrace an active lifestyle.",
            "de": "Motivierende Geschenke für Männer mit aktivem Lebensstil.",
            "ar": "هدايا تعزيزية للرجال الذين يتبنون أسلوب حياة نشط"
        },
        "excerpt": {
            "tr": "Bluetooth hoparlörden vücut analiz cihazına fitness hediyeleri",
            "en": "Fitness gifts from Bluetooth speakers to body analysis devices",
            "de": "Fitness-Geschenke von Bluetooth-Lautsprechern bis zu Körperanalysegeräten",
            "ar": "هدايا اللياقة من مكبرات الصوت بلوتوث إلى أجهزة تحليل الجسم"
        },
        "category": "gifts_men",
        "image_url": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.6,
        "tags": ["hediye", "erkek", "spor", "fitness"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE ERKEK - 5
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Babalar Günü İçin Anlamlı ve Kullanışlı Hediyeler",
            "en": "Meaningful and Practical Gifts for Father's Day",
            "de": "Bedeutungsvolle und praktische Geschenke für Vatertag",
            "ar": "هدايا ذات مغزى وعملية لعيد الأب"
        },
        "content": {
            "tr": "Babalar için hem duygusal hem de pratik değer taşıyan özel hediyeler:\n\n**1. Çok Fonksiyonlu Multi-Tool Set (₺400-1500)**\nLeatherman, Victorinox gibi markaların kaliteli multi-tool setleri, her durumda işe yarayan pratik hediyeler. Deri kılıf ile birlikte sunulabilir.\n\n**2. Kişiselleştirilmiş İsimli Zippo Çakmak (₺300-800)**\nKlasik Zippo çakmaklar, üzerine isim veya özel mesaj kazınarak kişiselleştirilebilir. Koleksiyonculuk değeri de var.\n\n**3. BBQ ve Mangal Seti (₺500-2000)**\nProfesyonel mangal aletleri, özel soslar ve baharat setleri, mangal yapmayı seven babalar için mükemmel.\n\n**4. Nostaljik Plak Çalar (₺800-3000)**\nVintage tasarımlı plak çalarlar, müzik seven babalar için duygusal ve estetik bir hediye. Bluetooth özellikli modeller modern kullanım sunuyor.\n\n**5. Araba İçi Teknoloji Aksesuarları (₺300-1200)**\nAraç içi hava temizleyici, telefon tutucu, dash cam gibi aksesuarlar, sürüş deneyimini iyileştirir.",
            "en": "Special gifts that carry both emotional and practical value for fathers.",
            "de": "Besondere Geschenke mit emotionalem und praktischem Wert für Väter.",
            "ar": "هدايا خاصة تحمل قيمة عاطفية وعملية للآباء"
        },
        "excerpt": {
            "tr": "Multi-tool setten plak çalara babalar için özel hediyeler",
            "en": "Special gifts for fathers from multi-tool sets to record players",
            "de": "Besondere Geschenke für Väter",
            "ar": "هدايا خاصة للآباء"
        },
        "category": "gifts_men",
        "image_url": "https://images.unsplash.com/photo-1560493676-04071c5f467b",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.7,
        "tags": ["hediye", "erkek", "babalar günü", "anlamlı"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
]

db.blog_posts.insert_many(gift_posts)
print(f"✅ Added {len(gift_posts)} gift posts")
print(f"Total posts: {db.blog_posts.count_documents({})}")
for cat in ["gifts_women", "gifts_men"]:
    print(f"  - {cat}: {db.blog_posts.count_documents({'category': cat})} posts")
