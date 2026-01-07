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

print("Clearing existing blog posts...")
db.blog_posts.delete_many({})

# Admin user zaten var, ID'sini alalım
admin_user = db.users.find_one({"role": "admin"}, {"_id": 0})
if not admin_user:
    print("Admin user not found. Please run seed_data.py first.")
    exit(1)

admin_user_id = admin_user["user_id"]
print(f"Using admin user: {admin_user_id}")

turkish_posts = [
    # MAKYAJ - 1
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Charlotte Tilbury Pillow Talk Ruj İncelemesi: Viral Olmasının Sebebi",
            "en": "Charlotte Tilbury Pillow Talk Lipstick Review: Why It Went Viral",
            "de": "Charlotte Tilbury Pillow Talk Lippenstift Bewertung",
            "ar": "مراجعة أحمر الشفاه Charlotte Tilbury Pillow Talk"
        },
        "content": {
            "tr": "Charlotte Tilbury'nin Pillow Talk ruju, sosyal medyada viral olmasının ardından makyaj dünyasının vazgeçilmez ürünlerinden biri haline geldi. Bu ikonik nude-rose tonu, her ten rengine uyum sağlayan özel formülüyle dikkat çekiyor.\n\nÜrün, kremsi dokusu sayesinde dudaklara kolayca uygulanıyor ve uzun süre kalıcılık sağlıyor. Özellikle ofis makyajı ve günlük kullanım için ideal. Formülünde bulunan nemlendirici bileşenler sayesinde dudaklar kurumadan gün boyu konforlu kullanım sunuyor.\n\nPillow Talk sadece bir ruj değil, aynı zamanda dudak kalemi ve göz farı seçenekleriyle de sunulan komple bir koleksiyon. Bu da makyajınızda uyumlu bir görünüm elde etmenizi kolaylaştırıyor.",
            "en": "Charlotte Tilbury's Pillow Talk lipstick has become one of the most essential products in the makeup world after going viral on social media. This iconic nude-rose shade stands out with its special formula that suits every skin tone.",
            "de": "Charlotte Tilburys Pillow Talk Lippenstift ist nach dem Viral-Werden in den sozialen Medien zu einem der wichtigsten Produkte in der Make-up-Welt geworden.",
            "ar": "أصبح أحمر الشفاه Pillow Talk من Charlotte Tilbury أحد أهم المنتجات في عالم المكياج"
        },
        "excerpt": {
            "tr": "Viral olan Charlotte Tilbury Pillow Talk rujunun popülerlik sırrı nedir?",
            "en": "What's the secret behind viral Charlotte Tilbury Pillow Talk lipstick?",
            "de": "Was ist das Geheimnis hinter dem viralen Charlotte Tilbury Pillow Talk Lippenstift?",
            "ar": "ما هو سر أحمر الشفاه الفيروسي Charlotte Tilbury Pillow Talk؟"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1631214524020-7e18db9a8f92",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Her ten rengine uygun evrensel ton\nUzun süre kalıcı formül\nDudakları kurumayan nemli yapı\nHem ruj hem de tamamlayıcı ürünler\nMat değil, doğal bitişli"
        },
        "cons": {
            "tr": "Premium fiyat segmentinde\nBazı kullanıcılarda renk transferi yapabiliyor\nTüp ambalaj tercih edilebilirdi"
        },
        "rating": 4.7,
        "tags": ["makyaj", "ruj", "charlotte tilbury", "viral", "nude"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # MAKYAJ - 2
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Rare Beauty Blush: Selena Gomez'in İmza Ürünü Hakkında Her Şey",
            "en": "Rare Beauty Blush: Everything About Selena Gomez's Signature Product",
            "de": "Rare Beauty Blush: Alles über Selena Gomez' Signature-Produkt",
            "ar": "Rare Beauty Blush: كل شيء عن منتج سيلينا غوميز المميز"
        },
        "content": {
            "tr": "Selena Gomez'in makyaj markası Rare Beauty'nin likit allığı, 2020'deki lansmanından bu yana sosyal medyada sürekli gündemde. Özellikle TikTok'ta viral olan bu ürün, yoğun pigmentasyonu ve uzun süre kalıcılığıyla dikkat çekiyor.\n\nLikit formülü sayesinde kolayca blend edilebilen allık, cilde doğal bir kızarıklık ve sağlıklı bir görünüm kazandırıyor. Az miktarın bile yeterli olması, ürünün uzun süre kullanılabilmesini sağlıyor.\n\nKimler için uygun? Özellikle yağlı ve karma ciltler için ideal. Formülü uzun süre matlaşmadan kalıyor. Kuru ciltlerde kullanmadan önce iyi bir nemlendirici kullanmanızı öneriyoruz.\n\nRenk seçenekleri her ten tonuna uygun şekilde geniş bir yelpazede sunuluyor. 'Happy' ve 'Joy' tonları en çok tercih edilen seçenekler arasında.",
            "en": "Selena Gomez's makeup brand Rare Beauty's liquid blush has been constantly trending on social media since its 2020 launch.",
            "de": "Das flüssige Rouge der Make-up-Marke Rare Beauty von Selena Gomez ist seit seiner Markteinführung im Jahr 2020 ständig in den sozialen Medien im Trend.",
            "ar": "أحمر الخدود السائل من ماركة Rare Beauty التابعة لسيلينا غوميز"
        },
        "excerpt": {
            "tr": "TikTok'un viral yıldızı Rare Beauty likit allık denemeye değer mi?",
            "en": "Is TikTok's viral star Rare Beauty liquid blush worth trying?",
            "de": "Ist das virale TikTok-Rouge von Rare Beauty einen Versuch wert?",
            "ar": "هل يستحق أحمر الخدود السائل Rare Beauty الفيروسي التجربة؟"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1596704017254-9b121068ec31",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Çok yoğun pigmentasyon - az kullanım yeterli\nDoğal ve sağlıklı bir görünüm\nTüm gün kalıcı\nGeniş renk seçeneği\nVegan ve cruelty-free"
        },
        "cons": {
            "tr": "Yoğun formül dikkatli kullanım gerektiriyor\nKuru ciltlerde nemlendirici gerekebilir\nFiyatı orta-üst segment"
        },
        "rating": 4.8,
        "tags": ["makyaj", "allık", "rare beauty", "selena gomez", "viral"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # CİLT BAKIMI - 1
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "La Roche-Posay Toleriane Ultra: Hassas Ciltler İçin Kurtuluş",
            "en": "La Roche-Posay Toleriane Ultra: Salvation for Sensitive Skin",
            "de": "La Roche-Posay Toleriane Ultra: Rettung für empfindliche Haut",
            "ar": "La Roche-Posay Toleriane Ultra: الخلاص للبشرة الحساسة"
        },
        "content": {
            "tr": "Hassas ciltler için ürün seçimi her zaman zor olmuştur. La Roche-Posay'ın Toleriane Ultra serisi, özellikle aşırı hassas ve alerjik reaksiyona yatkın ciltler için dermatolojik testlerden geçmiş güvenli bir seçenek sunuyor.\n\nÜrünün içeriğinde minimal sayıda bileşen bulunması, cilt tahrişi riskini en aza indiriyor. Termal su içeriği sayesinde cildi yatıştırıcı ve rahatlatıcı etki gösteriyor. Özellikle kızarıklık, kaşınma ve hassasiyet problemi yaşayan ciltler için ideal.\n\nGün içinde cildin ihtiyaç duyduğu nemi sağlarken, yağlı bir his bırakmıyor. Kokusu yok, parabensiz ve alkol içermiyor. Dermatolojik testlerden geçmiş olması, hassas cilt sahipleri için güven veriyor.\n\nKullanım önerisi: Sabah ve akşam temiz cilde ince bir tabaka halinde uygulayın. Özellikle kış aylarında cildin nem ihtiyacını karşılamak için mükemmel.",
            "en": "Product selection has always been difficult for sensitive skin. La Roche-Posay's Toleriane Ultra series offers a safe option that has passed dermatological tests.",
            "de": "Die Produktauswahl war für empfindliche Haut schon immer schwierig. Die Toleriane Ultra-Serie von La Roche-Posay bietet eine sichere Option.",
            "ar": "كان اختيار المنتجات صعبًا دائمًا للبشرة الحساسة"
        },
        "excerpt": {
            "tr": "Hassas ve alerjik ciltler için dermatolojik olarak test edilmiş güvenli bakım",
            "en": "Dermatologically tested safe care for sensitive and allergic skin",
            "de": "Dermatologisch getestete sichere Pflege für empfindliche und allergische Haut",
            "ar": "عناية آمنة تم اختبارها من قبل أطباء الجلد للبشرة الحساسة"
        },
        "category": "skincare",
        "image_url": "https://images.unsplash.com/photo-1620916566398-39f1143ab7be",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Minimal içerik listesi - hassas ciltler için güvenli\nKızarıklık ve tahrişi azaltıyor\nKokusuz ve paraben içermiyor\nDermatolojik testlerden geçmiş\nHızlı emilim, yağlı his yok"
        },
        "cons": {
            "tr": "Çok kuru ciltler için tek başına yetersiz kalabilir\nFiyatı yüksek\nAmbalaj şeffaf olduğu için içerik görünüyor"
        },
        "rating": 4.6,
        "tags": ["cilt bakımı", "hassas cilt", "nemlendirici", "la roche posay"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # CİLT BAKIMI - 2
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "CeraVe Hydrating Cleanser: Hassas Ciltler İçin Nazik Temizlik",
            "en": "CeraVe Hydrating Cleanser: Gentle Cleansing for Sensitive Skin",
            "de": "CeraVe Hydrating Cleanser: Sanfte Reinigung für empfindliche Haut",
            "ar": "CeraVe Hydrating Cleanser: تنظيف لطيف للبشرة الحساسة"
        },
        "content": {
            "tr": "CeraVe Hydrating Cleanser, hassas ciltler için özel olarak formüle edilmiş, yıkama sırasında cildin doğal nem bariyerini korumayı hedefleyen bir yüz temizleyici. Dermatolojik olarak test edilmiş bu ürün, cildi tahriş etmeden derinlemesine temizlik sağlıyor.\n\nİçeriğindeki seramidler, hyaluronik asit ve niacinamide, cilt bariyerini güçlendirirken cildin nem dengesini koruyor. Köpürmeyen kremsi yapısı, hassas ciltlerde bile rahatlıkla kullanılabiliyor.\n\nKimler için uygun? Özellikle hassas, kuru ve normal ciltler için idealdir. Akneli ciltler de rahatlıkla kullanabilir çünkü gözenekleri tıkamayan non-comedogenic bir formüle sahip. Parfüm içermemesi, hassasiyet riskini minimize ediyor.\n\nKullanım: Sabah ve akşam ıslak cilde masaj yaparak uygulayın, ardından bol suyla durulayın. Makyaj temizleme için de etkili.",
            "en": "CeraVe Hydrating Cleanser is a facial cleanser specially formulated for sensitive skin that aims to protect the skin's natural moisture barrier during washing.",
            "de": "CeraVe Hydrating Cleanser ist eine speziell für empfindliche Haut formulierte Gesichtsreinigung.",
            "ar": "CeraVe Hydrating Cleanser هو منظف للوجه مصمم خصيصًا للبشرة الحساسة"
        },
        "excerpt": {
            "tr": "Hassas ciltler için cildin nem bariyerini koruyan nazik temizleyici",
            "en": "Gentle cleanser that protects skin's moisture barrier for sensitive skin",
            "de": "Sanfte Reinigung, die die Feuchtigkeitsbarriere der Haut schützt",
            "ar": "منظف لطيف يحمي حاجز رطوبة البشرة"
        },
        "category": "skincare",
        "image_url": "https://images.unsplash.com/photo-1556229010-6c3f2c9ca5f8",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Cildin nem bariyerini korur\nSeramid, hyaluronik asit ve niacinamide içeriği\nParfüm ve sabun içermez\nNon-comedogenic - gözenekleri tıkamaz\nUygun fiyatlı ve ekonomik"
        },
        "cons": {
            "tr": "Çok yağlı ciltler daha köpüklü bir ürün tercih edebilir\nSu geçirmez makyaj için tek başına yetersiz\nBüyük ambalajı seyahatte taşımak zor"
        },
        "rating": 4.7,
        "tags": ["cilt bakımı", "temizleyici", "hassas cilt", "cerave"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE FİKİRLERİ KADIN
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Kadınlar İçin En İyi 5 Hediye Fikri: Her Bütçeye Uygun Seçenekler",
            "en": "Top 5 Gift Ideas for Women: Options for Every Budget",
            "de": "Die besten 5 Geschenkideen für Frauen: Optionen für jedes Budget",
            "ar": "أفضل 5 أفكار هدايا للنساء: خيارات لكل ميزانية"
        },
        "content": {
            "tr": "Sevdiklerinize hediye seçmek her zaman kolay değil. İşte kadınların her zaman beğeneceği, hem şık hem de kullanışlı hediye önerileri:\n\n**1. Lüks Cilt Bakım Seti (₺800-1500)**\nLa Roche-Posay, CeraVe veya The Ordinary gibi markaların set ürünleri, cilt bakımına önem veren kadınlar için mükemmel bir hediye. Temizleyici, serum, nemlendirici ve güneş kremi içeren setler, komple bir bakım rutini sunuyor.\n\n**2. Şık Deri Çanta (₺1200-3000)**\nKaliteli bir deri çanta, hem şık hem de uzun yıllar kullanılabilecek zamansız bir hediye. Michael Kors, Coach veya yerli markalar gibi seçenekler, her stile uygun modeller sunuyor. Klasik siyah veya kahverengi tonlar her kombinle uyumludur.\n\n**3. Aromaterapi Difüzör ve Uçucu Yağ Seti (₺400-800)**\nRahatlatıcı bir ev ortamı yaratmak isteyenler için ideal. Lavanta, okaliptüs ve portakal gibi yağlarla birlikte sunulan modern tasarım difüzörler, hem dekoratif hem de işlevsel.\n\n**4. Akıllı Fitness Saati (₺1500-4000)**\nSağlıklı yaşam ve sporu seven kadınlar için Apple Watch, Samsung Galaxy Watch veya Fitbit gibi seçenekler, hem şık hem de kullanışlı. Adım sayma, kalp ritmi takibi ve uyku analizi gibi özellikler sunuyor.\n\n**5. Kişiselleştirilmiş Takı (₺300-1200)**\nİsim veya özel bir tarih kazınmış kolye, bileklik veya küpe, duygusal değeri yüksek hediyelerdir. Altın, gümüş veya rose gold seçenekleriyle her zevke uygun modeller mevcut.",
            "en": "Choosing gifts for loved ones is not always easy. Here are gift suggestions that women will always love, both stylish and practical.",
            "de": "Geschenke für geliebte Menschen auszuwählen ist nicht immer einfach.",
            "ar": "اختيار الهدايا للأحباء ليس سهلاً دائمًا"
        },
        "excerpt": {
            "tr": "Cilt bakım setinden akıllı saate, kadınlar için özel hediye önerileri",
            "en": "Special gift suggestions for women, from skincare sets to smart watches",
            "de": "Besondere Geschenkvorschläge für Frauen",
            "ar": "اقتراحات هدايا خاصة للنساء"
        },
        "category": "gifts_women",
        "image_url": "https://images.unsplash.com/photo-1549465220-1a8b9238cd48",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.5,
        "tags": ["hediye", "kadın", "doğum günü", "özel gün"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE FİKİRLERİ ERKEK
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Erkeklere Hediye Rehberi: Modern ve Kullanışlı 5 Öneri",
            "en": "Gift Guide for Men: 5 Modern and Practical Suggestions",
            "de": "Geschenkführer für Männer: 5 moderne und praktische Vorschläge",
            "ar": "دليل الهدايا للرجال: 5 اقتراحات حديثة وعملية"
        },
        "content": {
            "tr": "Erkeklere hediye seçerken pratiklik ve kalite ön planda olmalı. İşte her erkek için uygun hediye önerileri:\n\n**1. Premium Tıraş Seti (₺600-1200)**\nGillette, Braun veya Philips gibi markaların elektrikli tıraş makineleri veya klasik tıraş bıçağı setleri, her gün kullanılabilecek kaliteli hediyeler. Aftershave ve tıraş köpüğü ile birlikte komple bir set sunabilirsiniz.\n\n**2. Kablosuz Kulak İçi Kulaklık (₺800-2500)**\nAirPods, Samsung Galaxy Buds veya JBL gibi markaların premium kulaklıkları, müzik seven erkekler için mükemmel. Aktif gürültü engelleme ve uzun pil ömrü özellikleriyle günlük kullanıma ideal.\n\n**3. Deri Cüzdan ve Kemer Seti (₺400-1000)**\nKaliteli deri ürünler, zamansız ve şık hediyelerdir. Siyah veya kahverengi klasik renkler, her tarz giyime uyum sağlar. Marka tercihinizde Pierre Cardin, Tommy Hilfiger gibi seçeneklere bakabilirsiniz.\n\n**4. Akıllı Spor Saati (₺1500-5000)**\nGarmin, Apple Watch veya Huawei gibi markaların spor özellikli modelleri, aktif yaşam tarzına sahip erkekler için ideal. GPS, nabız ölçümü ve su geçirmez özellikler sunar.\n\n**5. Whisky Tadım Seti veya Premium Kahve Makinesi (₺800-3000)**\nWhisky veya kahve tutkunları için özel tadım setleri veya Nespresso, De'Longhi gibi markaların kaliteli kahve makineleri, her gün keyif alacakları hediyelerdir.",
            "en": "When choosing gifts for men, practicality and quality should be a priority. Here are suitable gift suggestions for every man.",
            "de": "Bei der Auswahl von Geschenken für Männer sollten Praktikabilität und Qualität im Vordergrund stehen.",
            "ar": "عند اختيار الهدايا للرجال، يجب أن تكون العملية والجودة أولوية"
        },
        "excerpt": {
            "tr": "Tıraş setinden akıllı saate, erkekler için modern hediye önerileri",
            "en": "Modern gift suggestions for men, from shaving sets to smart watches",
            "de": "Moderne Geschenkvorschläge für Männer",
            "ar": "اقتراحات هدايا حديثة للرجال"
        },
        "category": "gifts_men",
        "image_url": "https://images.unsplash.com/photo-1513201099705-a9746e1e201f",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.4,
        "tags": ["hediye", "erkek", "teknoloji", "özel gün"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 1
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Atomic Habits - James Clear: Küçük Alışkanlıklar, Büyük Sonuçlar",
            "en": "Atomic Habits - James Clear: Tiny Changes, Remarkable Results",
            "de": "Atomic Habits - James Clear: Kleine Gewohnheiten, große Ergebnisse",
            "ar": "Atomic Habits - James Clear: عادات صغيرة، نتائج كبيرة"
        },
        "content": {
            "tr": "James Clear'ın 'Atomic Habits' kitabı, kişisel gelişim alanında son yılların en çok konuşulan eserlerinden biri. Kitap, küçük alışkanlık değişikliklerinin zamanla nasıl büyük dönüşümlere yol açtığını bilimsel veriler ve gerçek hayat örnekleriyle açıklıyor.\n\nKitabın temel mesajı basit ama güçlü: Her gün %1 daha iyi olmak, bir yıl sonra %37 daha iyi olmak demektir. Clear, alışkanlıkların nasıl oluştuğunu, beynin bu süreçte nasıl çalıştığını ve kötü alışkanlıklardan nasıl kurtulup iyi alışkanlıklar edinebileceğimizi detaylı olarak anlatıyor.\n\nKitapta öne çıkan kavramlar:\n• 4 Alışkanlık Yasası: Belirgin yap, çekici yap, kolay yap, tatmin edici yap\n• Kimlik tabanlı alışkanlıklar\n• Ortam tasarımının gücü\n• 2 dakika kuralı\n\nKimler okumalı? Hayatında kalıcı değişiklikler yapmak isteyen, hedeflerine ulaşmak için sistematik bir yol arayan herkes. Özellikle spor, beslenme, çalışma rutini veya kişisel gelişim alanında ilerleme kaydetmek isteyenler için ideal.",
            "en": "James Clear's 'Atomic Habits' is one of the most talked about works in personal development in recent years. The book explains how small habit changes lead to big transformations over time.",
            "de": "James Clears 'Atomic Habits' ist eines der meistdiskutierten Werke der Persönlichkeitsentwicklung der letzten Jahre.",
            "ar": "كتاب 'Atomic Habits' لجيمس كلير هو أحد أكثر الأعمال التي تحدث عنها في التنمية الشخصية"
        },
        "excerpt": {
            "tr": "Hayat değiştiren alışkanlıklar için bilimsel ve pratik rehber",
            "en": "Scientific and practical guide for life-changing habits",
            "de": "Wissenschaftlicher und praktischer Leitfaden für lebensverändernde Gewohnheiten",
            "ar": "دليل علمي وعملي للعادات التي تغير الحياة"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Bilimsel temelli, anlaşılır anlatım\nPratik uygulanabilir stratejiler\nGerçek hayat örnekleri\nHer yaştan okuyucuya uygun\nKalıcı değişim için sistematik yaklaşım"
        },
        "cons": {
            "tr": "Bazı kavramlar tekrar ediyor\nÖrnekler çoğunlukla Batı kültüründen\nHemen sonuç bekleyenler için zor"
        },
        "rating": 4.9,
        "tags": ["kitap", "kişisel gelişim", "alışkanlıklar", "motivasyon"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 2
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Sapiens - Yuval Noah Harari: İnsanlığın Kısa Tarihi",
            "en": "Sapiens - Yuval Noah Harari: A Brief History of Humankind",
            "de": "Sapiens - Yuval Noah Harari: Eine kurze Geschichte der Menschheit",
            "ar": "Sapiens - Yuval Noah Harari: تاريخ موجز للبشرية"
        },
        "content": {
            "tr": "Yuval Noah Harari'nin 'Sapiens' kitabı, insanlık tarihine farklı bir perspektiften bakan, düşündürücü ve zihin açıcı bir eser. Kitap, Homo sapiens'in 70.000 yıl önceki evriminden günümüze kadar olan yolculuğunu anlatıyor.\n\nHarari, insanlığın başarısının arkasındaki temel faktörleri üç büyük devrim olarak tanımlıyor:\n• Bilişsel Devrim (70.000 yıl önce): Dilin ve hayal gücünün gelişimi\n• Tarım Devrimi (12.000 yıl önce): Yerleşik hayata geçiş\n• Bilimsel Devrim (500 yıl önce): Modern bilimin doğuşu\n\nKitabın en çarpıcı yönlerinden biri, insanlığın 'ilerlemesi' konusunda sorduğu eleştirel sorular. Tarım devrimi gerçekten bir ilerleme miydi? Modern yaşam bizi daha mutlu mu etti? Bu sorulara verilen cevaplar, okuyucuyu derin düşüncelere sevk ediyor.\n\nKimler okumalı? Tarih, antropoloji, felsefe ve sosyoloji ile ilgilenen herkes. Günümüz dünyasını ve insanlığın geleceğini anlamak isteyenler için vazgeçilmez bir kaynak.",
            "en": "Yuval Noah Harari's 'Sapiens' is a thought-provoking and eye-opening work that looks at human history from a different perspective.",
            "de": "Yuval Noah Hararis 'Sapiens' ist ein zum Nachdenken anregendes und aufschlussreiches Werk.",
            "ar": "كتاب 'Sapiens' ليوفال نوح هراري هو عمل مثير للتفكير ومفتوح للعين"
        },
        "excerpt": {
            "tr": "İnsanlık tarihine farklı bir bakış: Evrimden günümüze Homo sapiens",
            "en": "A different perspective on human history: Homo sapiens from evolution to today",
            "de": "Eine andere Perspektive auf die Menschheitsgeschichte",
            "ar": "منظور مختلف لتاريخ البشرية"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Çok geniş bir perspektif sunuyor\nAnlaşılır ve akıcı anlatım\nBilimsel verilerle desteklenmiş\nDüşünmeye sevk eden sorular\nGeleceğe dair önemli çıkarımlar"
        },
        "cons": {
            "tr": "Bazı tezler tartışmalı\nÇok detaylı olabilir\nPesimist bir ton hakimm\nBazı bölümler ağır ilerliyor"
        },
        "rating": 4.8,
        "tags": ["kitap", "tarih", "felsefe", "antropoloji", "sapiens"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
]

print(f"\nAdding {len(turkish_posts)} Turkish content posts...")
db.blog_posts.insert_many(turkish_posts)

print("\n✅ Turkish content seeded successfully!")
print(f"Total posts in database: {db.blog_posts.count_documents({})}")

# Kategori bazında sayıları göster
for category in ["makeup", "skincare", "gifts_women", "gifts_men", "books"]:
    count = db.blog_posts.count_documents({"category": category})
    print(f"  - {category}: {count} posts")
