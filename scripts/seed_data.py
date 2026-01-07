import os
import sys
from pymongo import MongoClient
from datetime import datetime, timezone
import uuid

sys.path.append('/app/backend')
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

print("Seeding database...")

admin_user_id = f"user_{uuid.uuid4().hex[:12]}"
admin_password = pwd_context.hash("admin123")

db.users.delete_many({})
db.blog_posts.delete_many({})
db.reviews.delete_many({})
db.favorites.delete_many({})
db.user_sessions.delete_many({})

admin_user = {
    "user_id": admin_user_id,
    "email": "admin@lumina.com",
    "name": "Admin User",
    "password_hash": admin_password,
    "role": "admin",
    "created_at": datetime.now(timezone.utc).isoformat()
}
db.users.insert_one(admin_user)
print(f"Created admin user: admin@lumina.com / admin123")

sample_posts = [
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "en": "Best Lipsticks for Every Occasion",
            "tr": "Her Ortam İçin En İyi Rujlar",
            "de": "Die besten Lippenstifte für jeden Anlass",
            "ar": "أفضل أحمر الشفاه لكل مناسبة"
        },
        "content": {
            "en": "Discover the perfect lipstick shades that will complement your style for any event. From bold reds to subtle nudes, we've tested and reviewed the best formulas that stay put all day long. These lipsticks offer incredible pigmentation, comfortable wear, and long-lasting color that won't fade or transfer.",
            "tr": "Her etkinlik için tarzınıza uygun mükemmel ruj tonlarını keşfedin. Cesur kırmızılardan doğal renklere kadar, gün boyu kalıcı en iyi formülleri test ettik ve inceledik.",
            "de": "Entdecken Sie die perfekten Lippenstifttöne, die Ihren Stil für jedes Event ergänzen.",
            "ar": "اكتشف ألوان أحمر الشفاه المثالية التي ستكمل أسلوبك لأي حدث."
        },
        "excerpt": {
            "en": "Find your perfect lipstick shade for any occasion with our comprehensive guide",
            "tr": "Kapsamlı rehberimizle her durum için mükemmel ruj tonunuzu bulun",
            "de": "Finden Sie Ihren perfekten Lippenstifton für jeden Anlass",
            "ar": "ابحث عن لون أحمر الشفاه المثالي لأي مناسبة"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1615793685200-5802ff8bbea7",
        "author_id": admin_user_id,
        "author_name": "Admin User",
        "pros": {
            "en": "Long-lasting formula\nHigh pigmentation\nComfortable wear\nWide range of shades"
        },
        "cons": {
            "en": "Can be drying on some skin types\nPremium pricing"
        },
        "rating": 4.5,
        "tags": ["lipstick", "makeup", "beauty"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "en": "Ultimate Skincare Routine for Glowing Skin",
            "tr": "Işıltılı Cilt İçin En İyi Cilt Bakım Rutini",
            "de": "Die ultimative Hautpflegeroutine für strahlende Haut",
            "ar": "روتين العناية بالبشرة النهائي لبشرة متوهجة"
        },
        "content": {
            "en": "Achieve radiant, healthy skin with this comprehensive skincare routine. We break down each step, from cleansing to moisturizing, and recommend the best products for every skin type. Learn about the importance of double cleansing, the benefits of serums, and how to choose the right moisturizer for your skin's unique needs.",
            "tr": "Bu kapsamlı cilt bakım rutini ile parlak, sağlıklı bir cilde kavuşun. Temizlikten nemlendirmeye her adımı açıklıyor ve her cilt tipi için en iyi ürünleri öneriyoruz.",
            "de": "Erreichen Sie strahlende, gesunde Haut mit dieser umfassenden Hautpflegeroutine.",
            "ar": "احصل على بشرة صحية ومتوهجة مع روتين العناية بالبشرة الشامل."
        },
        "excerpt": {
            "en": "Step-by-step guide to achieving healthy, glowing skin",
            "tr": "Sağlıklı, parlak cilde ulaşmak için adım adım rehber",
            "de": "Schritt-für-Schritt-Anleitung für gesunde, strahlende Haut",
            "ar": "دليل خطوة بخطوة للحصول على بشرة صحية ومتوهجة"
        },
        "category": "skincare",
        "image_url": "https://images.unsplash.com/photo-1765963449601-02d96e3dcfcb",
        "author_id": admin_user_id,
        "author_name": "Admin User",
        "pros": {
            "en": "Suitable for all skin types\nAffordable products\nVisible results in 4 weeks\nNatural ingredients"
        },
        "cons": {
            "en": "Requires consistency\nTime-consuming routine"
        },
        "rating": 4.8,
        "tags": ["skincare", "routine", "beauty", "glowing skin"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "en": "Perfect Gift Ideas for Her",
            "tr": "Onun İçin Mükemmel Hediye Fikirleri",
            "de": "Perfekte Geschenkideen für Sie",
            "ar": "أفكار هدايا مثالية لها"
        },
        "content": {
            "en": "Finding the perfect gift for the special woman in your life doesn't have to be difficult. From luxurious skincare sets to elegant jewelry, we've curated a collection of thoughtful gift ideas that she'll absolutely love. Whether it's for a birthday, anniversary, or just because, these gifts are sure to make her smile.",
            "tr": "Hayatınızdaki özel kadın için mükemmel hediyeyi bulmak zor olmak zorunda değil. Lüks cilt bakım setlerinden zarif takılara kadar, kesinlikle seveceği düşünceli hediye fikirlerini bir araya getirdik.",
            "de": "Das perfekte Geschenk für die besondere Frau in Ihrem Leben zu finden, muss nicht schwierig sein.",
            "ar": "العثور على الهدية المثالية للمرأة المميزة في حياتك لا يجب أن يكون صعباً."
        },
        "excerpt": {
            "en": "Thoughtful and elegant gift ideas that she'll love",
            "tr": "Seveceği düşünceli ve zarif hediye fikirleri",
            "de": "Durchdachte und elegante Geschenkideen, die sie lieben wird",
            "ar": "أفكار هدايا مدروسة وأنيقة ستحبها"
        },
        "category": "gifts_women",
        "image_url": "https://images.unsplash.com/photo-1700045530510-6e03007a8f48",
        "author_id": admin_user_id,
        "author_name": "Admin User",
        "rating": 4.6,
        "tags": ["gifts", "women", "birthday", "anniversary"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "en": "Best Gifts for Men: Modern and Practical",
            "tr": "Erkekler İçin En İyi Hediyeler: Modern ve Pratik",
            "de": "Die besten Geschenke für Männer: Modern und praktisch",
            "ar": "أفضل الهدايا للرجال: عصرية وعملية"
        },
        "content": {
            "en": "Shopping for men can be challenging, but we've made it easy with this curated list of modern and practical gift ideas. From tech gadgets to grooming essentials, these gifts combine style with functionality. Whether he's into fitness, fashion, or technology, you'll find something perfect here.",
            "tr": "Erkekler için alışveriş yapmak zor olabilir, ancak bu modern ve pratik hediye fikirleri listesiyle kolaylaştırdık. Teknoloji aletlerinden bakım ürünlerine kadar, bu hediyeler stili işlevsellikle birleştiriyor.",
            "de": "Das Einkaufen für Männer kann eine Herausforderung sein, aber wir haben es mit dieser kuratierten Liste moderner und praktischer Geschenkideen einfach gemacht.",
            "ar": "قد يكون التسوق للرجال تحدياً، لكننا جعلناه سهلاً مع هذه القائمة من أفكار الهدايا العصرية والعملية."
        },
        "excerpt": {
            "en": "Modern gift ideas that every man will appreciate",
            "tr": "Her erkeğin takdir edeceği modern hediye fikirleri",
            "de": "Moderne Geschenkideen, die jeder Mann zu schätzen weiß",
            "ar": "أفكار هدايا عصرية سيقدرها كل رجل"
        },
        "category": "gifts_men",
        "image_url": "https://images.unsplash.com/photo-1734973451229-05c311a7f2db",
        "author_id": admin_user_id,
        "author_name": "Admin User",
        "rating": 4.4,
        "tags": ["gifts", "men", "gadgets", "grooming"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "en": "Must-Read Books of the Year",
            "tr": "Yılın Mutlaka Okunması Gereken Kitapları",
            "de": "Die Must-Read-Bücher des Jahres",
            "ar": "الكتب التي يجب قراءتها هذا العام"
        },
        "content": {
            "en": "Discover this year's most captivating books across various genres. From thought-provoking fiction to inspiring non-fiction, these books have captured readers' hearts worldwide. We've compiled reviews and insights to help you choose your next great read.",
            "tr": "Çeşitli türlerdeki bu yılın en büyüleyici kitaplarını keşfedin. Düşündürücü kurgulardan ilham verici kurgusal olmayan eserlere kadar, bu kitaplar dünya çapında okuyucuların kalbini kazandı.",
            "de": "Entdecken Sie die fesselndsten Bücher des Jahres in verschiedenen Genres.",
            "ar": "اكتشف أكثر الكتب إثارة للاهتمام هذا العام عبر مختلف الأنواع."
        },
        "excerpt": {
            "en": "Discover this year's most captivating reads",
            "tr": "Bu yılın en büyüleyici okumalarını keşfedin",
            "de": "Entdecken Sie die fesselndsten Bücher des Jahres",
            "ar": "اكتشف أكثر الكتب إثارة للاهتمام هذا العام"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1632861116304-b27d2121a59b",
        "author_id": admin_user_id,
        "author_name": "Admin User",
        "rating": 4.7,
        "tags": ["books", "reading", "literature", "reviews"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "en": "Eyeshadow Palettes Worth the Investment",
            "tr": "Yatırıma Değer Far Paletleri",
            "de": "Lidschatten-Paletten, die sich lohnen",
            "ar": "لوحات ظلال العيون التي تستحق الاستثمار"
        },
        "content": {
            "en": "Not all eyeshadow palettes are created equal. We've tested dozens of palettes to bring you the ones that truly deliver on pigmentation, blendability, and longevity. These palettes offer versatile shades for both everyday looks and dramatic evening styles.",
            "tr": "Tüm far paletleri aynı şekilde yaratılmamıştır. Pigmentasyon, karıştırılabilirlik ve dayanıklılık konusunda gerçekten sonuç veren paletleri size getirmek için düzinelerce paleti test ettik.",
            "de": "Nicht alle Lidschatten-Paletten sind gleich. Wir haben Dutzende von Paletten getestet.",
            "ar": "ليست كل لوحات ظلال العيون متساوية. لقد اختبرنا عشرات اللوحات."
        },
        "excerpt": {
            "en": "Premium eyeshadow palettes that deliver amazing results",
            "tr": "Muhteşem sonuçlar veren premium far paletleri",
            "de": "Premium-Lidschatten-Paletten mit erstaunlichen Ergebnissen",
            "ar": "لوحات ظلال عيون فاخرة تقدم نتائج مذهلة"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1544838673-1a1acb7e049d",
        "author_id": admin_user_id,
        "author_name": "Admin User",
        "pros": {
            "en": "Highly pigmented\nSmooth application\nLong-lasting\nVersatile shades"
        },
        "cons": {
            "en": "Higher price point\nMay require primer"
        },
        "rating": 4.6,
        "tags": ["eyeshadow", "makeup", "palette"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
]

db.blog_posts.insert_many(sample_posts)
print(f"Created {len(sample_posts)} sample blog posts")

print("\nDatabase seeded successfully!")
print("\nAdmin credentials:")
print("Email: admin@lumina.com")
print("Password: admin123")
