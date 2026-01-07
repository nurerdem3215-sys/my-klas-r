import os
import sys
from pymongo import MongoClient
from datetime import datetime, timezone
import uuid

sys.path.append('/app/backend')

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

admin_user = db.users.find_one({"role": "admin"}, {"_id": 0})
if not admin_user:
    print("Admin user not found.")
    exit(1)

admin_user_id = admin_user["user_id"]

additional_posts = [
    # MAKYAJ - 3
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Maybelline Sky High Maskara: Uzun Kirpikler İçin Bütçe Dostu Seçenek",
            "en": "Maybelline Sky High Mascara: Budget-Friendly Option for Long Lashes",
            "de": "Maybelline Sky High Mascara: Budgetfreundliche Option",
            "ar": "ماسكارا Maybelline Sky High: خيار اقتصادي"
        },
        "content": {
            "tr": "Maybelline'ın Sky High maskarası, uygun fiyatıyla premium performans sunan bir ürün olarak büyük ilgi gördü. Özellikle uzatıcı etkisi ve doğal görünümüyle öne çıkıyor.\n\nBambu özü ve lifleri içeren formülü, kirpikleri beslerken uzun ve hacimli bir görünüm sağlıyor. Fırçası ince ve esnek yapısıyla alt kirpiklere bile kolayca ulaşıyor. Tüm gün boyunca dağılma ve akma yapmıyor.\n\nEn büyük avantajı fiyat-performans oranı. Yüksek fiyatlı markaların maskaralarına alternatif arayan herkes için mükemmel. Özellikle günlük kullanım için ideal.\n\nSu geçirmez versiyonu da mevcut, bu da yaz aylarında veya özel günlerde tercih edilebilir. Göz makyajı temizleyici ile kolayca çıkarılabiliyor.",
            "en": "Maybelline's Sky High mascara has received great attention as a product that offers premium performance at an affordable price.",
            "de": "Die Sky High Mascara von Maybelline hat große Aufmerksamkeit erregt.",
            "ar": "حظيت ماسكارا Sky High من Maybelline باهتمام كبير"
        },
        "excerpt": {
            "tr": "Uygun fiyatlı ama yüksek performanslı maskara arayanlar için",
            "en": "For those looking for affordable but high-performance mascara",
            "de": "Für diejenigen, die nach erschwinglicher, aber leistungsstarker Mascara suchen",
            "ar": "لمن يبحثون عن ماسكارا بأسعار معقولة وأداء عالٍ"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1512496015851-a90fb38ba796",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Uygun fiyat\nUzatıcı ve hacim verici etki\nTüm gün kalıcı\nİnce fırça ile kolay uygulama\nSu geçirmez seçenek mevcut"
        },
        "cons": {
            "tr": "Çok kuru kirpiklerde topaklanabilir\nAşırı hacim isteyenler için yetersiz\nAmbalaj plastik hissediyor"
        },
        "rating": 4.5,
        "tags": ["makyaj", "maskara", "maybelline", "kirpik"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # MAKYAJ - 4
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Fenty Beauty Pro Filt'r Foundation: Her Ten Tonu İçin Mükemmel Kaplama",
            "en": "Fenty Beauty Pro Filt'r Foundation: Perfect Coverage for Every Skin Tone",
            "de": "Fenty Beauty Pro Filt'r Foundation: Perfekte Abdeckung",
            "ar": "Fenty Beauty Pro Filt'r Foundation: تغطية مثالية"
        },
        "content": {
            "tr": "Rihanna'nın makyaj markası Fenty Beauty, 50'den fazla ton seçeneğiyle sektörde devrim yarattı. Pro Filt'r Foundation, her ten tonuna uygun seçenek sunan geniş renk yelpazesiyle dikkat çekiyor.\n\nYağlı ve karma ciltler için özel olarak formüle edilmiş bu fondöten, mat bir bitiş sunarken gözenekleri tıkamıyor. Orta-tam kaplama sağlayan formülü, leke ve kusurları etkili bir şekilde örtüyor.\n\nUzun süre kalıcı olması ve yağ kontrolü sağlaması, özellikle yağlı ciltler için büyük avantaj. Ancak kuru ciltlerde iyi bir nemlendirici ve primer kullanımı şart.\n\nÖnerilen kullanım: Temiz ve nemlendirilmiş cilde, makyaj süngeri veya fırça ile ince tabakalar halinde uygulayın. Az miktarla başlayıp ihtiyaca göre artırın.",
            "en": "Rihanna's makeup brand Fenty Beauty revolutionized the industry with over 50 shade options.",
            "de": "Rihannas Make-up-Marke Fenty Beauty revolutionierte die Branche.",
            "ar": "أحدثت ماركة المكياج Fenty Beauty لريهانا ثورة في الصناعة"
        },
        "excerpt": {
            "tr": "50+ ton seçeneği ve uzun süre kalıcı mat kaplamayla öne çıkan fondöten",
            "en": "Foundation with 50+ shade options and long-lasting matte coverage",
            "de": "Foundation mit über 50 Farbtönen",
            "ar": "كريم أساس مع أكثر من 50 درجة لونية"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "50+ ton geniş renk seçeneği\nYağlı ciltler için ideal\nUzun süre mat kalıyor\nGözenekleri tıkamıyor\nOrta-tam kaplama"
        },
        "cons": {
            "tr": "Kuru ciltlerde kurutabilir\nPrimer kullanımı gerekli\nYüksek fiyat segmenti\nAmbalaj hantal olabilir"
        },
        "rating": 4.6,
        "tags": ["makyaj", "fondöten", "fenty beauty", "rihanna"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # MAKYAJ - 5
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "NYX Epic Ink Liner: Keskin Çizgiler İçin Uygun Fiyatlı Eyeliner",
            "en": "NYX Epic Ink Liner: Affordable Eyeliner for Sharp Lines",
            "de": "NYX Epic Ink Liner: Erschwinglicher Eyeliner",
            "ar": "NYX Epic Ink Liner: آيلاينر بأسعار معقولة"
        },
        "content": {
            "tr": "NYX'in Epic Ink Liner'ı, keskin ve net çizgiler çekmek isteyenler için mükemmel bir seçenek. Keçeli ucu sayesinde hemince hem de kalın çizgiler kolayca çizilebiliyor.\n\nFormülü su geçirmez ve uzun süre kalıcı. Yağlı göz kapaklarında bile akma veya dağılma yapmıyor. Siyah rengi yoğun ve mat, göz makyajınıza dramatik bir etki katıyor.\n\nHem makyaj yeni başlayanlar hem de profesyoneller için uygun. Keçeli ucu kontrollü ve kolay bir uygulama sağlıyor. Cat-eye veya grafik liner görünümleri için ideal.\n\nÇıkarılması: Su geçirmez göz makyajı temizleyici veya micellar su ile kolayca temizlenebiliyor. Fiyatı da oldukça uygun, yüksek performans sunuyor.",
            "en": "NYX's Epic Ink Liner is a perfect choice for those who want to draw sharp and precise lines.",
            "de": "Der Epic Ink Liner von NYX ist die perfekte Wahl für scharfe Linien.",
            "ar": "Epic Ink Liner من NYX هو الخيار الأمثل للخطوط الحادة"
        },
        "excerpt": {
            "tr": "Keskin çizgiler ve su geçirmez formül: Uygun fiyatlı eyeliner",
            "en": "Sharp lines and waterproof formula: Affordable eyeliner",
            "de": "Scharfe Linien und wasserfeste Formel",
            "ar": "خطوط حادة وتركيبة مقاومة للماء"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1583241800698-7449f5dc94bd",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Çok uygun fiyat\nKeskin ve net çizgiler\nSu geçirmez formül\nKeçeli uç kolay uygulama\nYoğun siyah renk"
        },
        "cons": {
            "tr": "Ucu zamanla aşınabilir\nÇok yağlı kapaklarda primer gerekebilir\nRenkli seçenek sınırlı"
        },
        "rating": 4.4,
        "tags": ["makyaj", "eyeliner", "nyx", "göz makyajı"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # CİLT BAKIMI - 3
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "The Ordinary Niacinamide 10% + Zinc 1%: Gözenek ve Leke Bakımı",
            "en": "The Ordinary Niacinamide 10% + Zinc 1%: Pore and Blemish Care",
            "de": "The Ordinary Niacinamide 10% + Zinc 1%: Poren- und Unreinheitenpflege",
            "ar": "The Ordinary Niacinamide 10% + Zinc 1%: العناية بالمسام والعيوب"
        },
        "content": {
            "tr": "The Ordinary'nin en popüler ürünlerinden biri olan Niacinamide serum, gözenek görünümünü azaltmak ve cildi dengelemek isteyenler için harika bir seçenek. %10 niacinamide ve %1 çinko içeriğiyle öne çıkıyor.\n\nYağ üretimini dengelemeye yardımcı olurken, ciltteki lekeleri açmaya da katkı sağlıyor. Hassas ciltlerde bile kullanılabilecek kadar nazik. Su bazlı formülü hafif ve hızlı emiliyor.\n\nKimler kullanmalı? Özellikle yağlı, karma ve akneye yatkın ciltler için ideal. Gözenek sorunu yaşayanlar ve cilt tonunu eşitlemek isteyenler fayda görebilir. Hassas ciltliler az miktarla başlayıp cilt tepkisini gözlemlemeli.\n\nKullanım: Temizlenmiş cilde, toner sonrası ve nemlendirici öncesinde 3-4 damla uygulayın. Sabah ve akşam kullanılabilir. C vitamini ile aynı anda kullanımdan kaçının.",
            "en": "One of The Ordinary's most popular products, Niacinamide serum is a great choice for those who want to reduce pore appearance.",
            "de": "Eines der beliebtesten Produkte von The Ordinary, das Niacinamide-Serum.",
            "ar": "واحد من أكثر منتجات The Ordinary شعبية"
        },
        "excerpt": {
            "tr": "Gözenek ve yağ kontrolü için uygun fiyatlı ve etkili serum",
            "en": "Affordable and effective serum for pore and oil control",
            "de": "Erschwingliches und wirksames Serum",
            "ar": "سيروم بأسعار معقولة وفعال"
        },
        "category": "skincare",
        "image_url": "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Çok uygun fiyat\nGözenek görünümünü azaltır\nYağ üretimini dengeler\nLeke açıcı etki\nHafif ve hızlı emilen formül"
        },
        "cons": {
            "tr": "Hassas ciltlerde kızarıklık yapabilir\nC vitamini ile kullanılmamalı\nTek başına nemlendirme sağlamaz\nAmbalaj cam ve kırılgan"
        },
        "rating": 4.5,
        "tags": ["cilt bakımı", "serum", "niacinamide", "the ordinary"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # CİLT BAKIMI - 4
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Bioderma Sensibio H2O: Hassas Ciltler İçin Makyaj Temizleme Suyu",
            "en": "Bioderma Sensibio H2O: Makeup Remover for Sensitive Skin",
            "de": "Bioderma Sensibio H2O: Make-up-Entferner für empfindliche Haut",
            "ar": "Bioderma Sensibio H2O: مزيل مكياج للبشرة الحساسة"
        },
        "content": {
            "tr": "Bioderma'nın Sensibio H2O micellar suyu, özellikle hassas ciltler için geliştirilmiş efsanevi bir ürün. Makyaj temizleme konusunda dünyanın en çok satan ürünlerinden biri.\n\nMicellar teknoloji sayesinde cildi tahriş etmeden makyajı etkili bir şekilde temizliyor. Su ile durulamaya gerek yok, pamuk ile silmek yeterli. Cildin doğal pH dengesini korurken temizliyor.\n\nİçeriğinde alkol, parfüm ve sabun bulunmuyor. Göz çevresinde bile güvenle kullanılabilir. Dermatolojik ve oftalmolojik testlerden geçmiş.\n\nHassas cilt sahipleri için neden ideal? Cildi yatıştırıcı ve rahatlatıcı etki yapıyor. Kızarıklık ve tahrişe neden olmuyor. Her yaştan ve her cilt tipinden kullanıcı için uygun.\n\nEkonomik kullanım: Az miktarla bile etkili temizlik sağlıyor. Büyük şişeleri uzun süre kullanılabiliyor.",
            "en": "Bioderma's Sensibio H2O micellar water is a legendary product developed especially for sensitive skin.",
            "de": "Das Sensibio H2O Mizellenwasser von Bioderma ist ein legendäres Produkt.",
            "ar": "ماء ميسيلار Sensibio H2O من Bioderma هو منتج أسطوري"
        },
        "excerpt": {
            "tr": "Hassas ciltler için durulamaya gerek olmayan etkili temizlik",
            "en": "Effective cleansing without rinsing for sensitive skin",
            "de": "Effektive Reinigung ohne Spülen",
            "ar": "تنظيف فعال بدون شطف"
        },
        "category": "skincare",
        "image_url": "https://images.unsplash.com/photo-1570554886111-e80fcca6a029",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Hassas ciltler için ideal\nDurulamaya gerek yok\nGöz makyajını da temizler\nAlkol, parfüm ve sabun içermez\nEkonomik kullanım"
        },
        "cons": {
            "tr": "Su geçirmez makyaj için yetersiz kalabilir\nŞişesi büyük ve taşımak zor\nFiyatı orta-üst segment"
        },
        "rating": 4.8,
        "tags": ["cilt bakımı", "temizlik", "micellar su", "bioderma", "hassas cilt"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # CİLT BAKIMI - 5
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Neutrogena Hydro Boost: Hyaluronik Asit ile Yoğun Nemlendirme",
            "en": "Neutrogena Hydro Boost: Intense Hydration with Hyaluronic Acid",
            "de": "Neutrogena Hydro Boost: Intensive Feuchtigkeitspflege",
            "ar": "Neutrogena Hydro Boost: ترطيب مكثف"
        },
        "content": {
            "tr": "Neutrogena'nın Hydro Boost serisi, özellikle susuz ve kuru ciltler için geliştirilmiş etkili bir nemlendirici. Ana bileşeni hyaluronik asit, cildin nem tutma kapasitesini artırıyor.\n\nJel-krem dokusu hafif ve yapışkan değil. Ciltte hızla emilirken yoğun nemlendirme sağlıyor. Sabahları makyaj altı olarak da rahatlıkla kullanılabilir.\n\nHer cilt tipi için uygun mu? Normal, karma ve kuru ciltler için mükemmel. Yağlı ciltler tercih edebilir ama yaz aylarında biraz ağır gelebilir. Hassas ciltlerde test edilmesi önerilir.\n\nÖzel formülü: Hyaluronik asit 1000 kata kadar nem tutucu özelliğiyle bilinir. Bu nemlendirici, cildin sıkılık hissini gideriyor ve pürüzsüz bir görünüm sağlıyor.\n\nKullanım: Sabah ve akşam temiz cilde ince bir tabaka halinde uygulayın. Göz çevresinde de kullanılabilir.",
            "en": "Neutrogena's Hydro Boost series is an effective moisturizer developed especially for dehydrated and dry skin.",
            "de": "Die Hydro Boost-Serie von Neutrogena ist eine wirksame Feuchtigkeitscreme.",
            "ar": "سلسلة Hydro Boost من Neutrogena هي مرطب فعال"
        },
        "excerpt": {
            "tr": "Hyaluronik asit ile susuz ciltler için yoğun nemlendirme",
            "en": "Intense hydration for dehydrated skin with hyaluronic acid",
            "de": "Intensive Feuchtigkeitspflege mit Hyaluronsäure",
            "ar": "ترطيب مكثف مع حمض الهيالورونيك"
        },
        "category": "skincare",
        "image_url": "https://images.unsplash.com/photo-1620916566398-39f1143ab7be",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Yoğun nemlendirme sağlar\nHyaluronik asit içeriği\nHafif jel-krem doku\nHızlı emilim\nMakyaj altı olarak uygun"
        },
        "cons": {
            "tr": "Çok kuru ciltler için tek başına yeter\nYağlı ciltlerde ağır gelebilir\nParfümlü versiyon hassas ciltleri tahriş edebilir"
        },
        "rating": 4.6,
        "tags": ["cilt bakımı", "nemlendirici", "hyaluronik asit", "neutrogena"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE KADIN - 2
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Şık ve Anlamlı Kadın Hediye Fikirleri: Özel Günler İçin",
            "en": "Elegant and Meaningful Gift Ideas for Women: For Special Days",
            "de": "Elegante und bedeutungsvolle Geschenkideen für Frauen",
            "ar": "أفكار هدايا أنيقة وذات مغزى للنساء"
        },
        "content": {
            "tr": "Kadınlara özel günlerde verilecek hediyeler, hem estetik hem de duygusal değer taşımalı. İşte sevdiklerinizi mutlu edecek seçkin hediye önerileri:\n\n**1. Spa ve Wellness Paketi (₺500-1500)**\nMasaj, cilt bakımı ve aromaterapi içeren spa günü deneyimi, rahatlamaya ihtiyaç duyan kadınlar için ideal. Yerel spa merkezlerinin paket seçeneklerini değerlendirebilirsiniz.\n\n**2. Designer Güneş Gözlüğü (₺800-2500)**\nRay-Ban, Prada veya Gucci gibi markaların klasik modelleri, hem şık hem de işlevsel. Her mevsim kullanılabilecek zamansız bir hediye.\n\n**3. Kaliteli Ev Tekstili Seti (₺600-1800)**\nYüksek iplik sayılı pamuklu çarşaf setleri, yumuşak bornozlar veya lüks havlular, konfor seven kadınlar için mükemmel. Markalar: Chakra, Yataş Home, Pierre Cardin.\n\n**4. Dijital Fotoğraf Çerçevesi (₺700-1500)**\nAnıları canlı tutan dijital çerçeveler, fotoğraf severlerin favorisi. Wi-Fi bağlantılı modeller uzaktan fotoğraf göndermeye olanak tanıyor.\n\n**5. Kaliteli Yoga Matı ve Aksesuar Seti (₺400-1200)**\nYoga ve pilates yapanlar için profesyonel mat, blok ve kayış setleri. Manduka, Lululemon gibi markalar kalite ve dayanıklılık sunuyor.",
            "en": "Gifts for women on special occasions should carry both aesthetic and emotional value.",
            "de": "Geschenke für Frauen zu besonderen Anlässen sollten sowohl ästhetischen als auch emotionalen Wert haben.",
            "ar": "يجب أن تحمل الهدايا للنساء في المناسبات الخاصة قيمة جمالية وعاطفية"
        },
        "excerpt": {
            "tr": "Spa paketinden designer gözlüğe özel hediye seçenekleri",
            "en": "Special gift options from spa packages to designer glasses",
            "de": "Besondere Geschenkoptionen von Spa-Paketen bis Designer-Brillen",
            "ar": "خيارات هدايا خاصة من باقات السبا إلى النظارات المصممة"
        },
        "category": "gifts_women",
        "image_url": "https://images.unsplash.com/photo-1513201099705-a9746e1e201f",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.6,
        "tags": ["hediye", "kadın", "spa", "wellness"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE KADIN - 3
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Teknoloji Sever Kadınlar İçin 5 Harika Hediye",
            "en": "5 Great Gifts for Tech-Savvy Women",
            "de": "5 großartige Geschenke für technikaffine Frauen",
            "ar": "5 هدايا رائعة للنساء المهتمات بالتكنولوجيا"
        },
        "content": {
            "tr": "Teknolojiye ilgi duyan kadınlar için hem şık hem de fonksiyonel hediye seçenekleri:\n\n**1. iPad veya Tablet (₺3000-8000)**\nApple iPad veya Samsung Galaxy Tab, çizim yapmak, okumak ve çalışmak için mükemmel. Apple Pencil ile birlikte alınırsa dijital sanat için ideal.\n\n**2. Akıllı Ev Asistanı (₺800-2000)**\nAmazon Echo veya Google Nest Hub, müzik çalmadan akıllı ev kontrolüne kadar birçok işlevi yerine getirir. Pratik ve teknolojik bir hediye.\n\n**3. Profesyonel Saç Düzleştirici (₺1200-3500)**\nGHD, Dyson Corrale gibi premium markalar, saç sağlığını korurken mükemmel sonuçlar veriyor. Sıcaklık kontrollü ve hızlı ısınan modeller tercih edilmeli.\n\n**4. Kablosuz Şarj Standı (₺300-800)**\nŞık tasarımlı kablosuz şarj istasyonları, telefon, saat ve kulaklığı aynı anda şarj edebiliyor. Minimal ve modern görünümlü.\n\n**5. E-Kitap Okuyucu (₺800-1800)**\nKindle Paperwhite veya Kobo, kitap severler için ideal. Göz dostu ekranı ve hafif tasarımı sayesinde her yerde rahat okuma imkanı sunuyor.",
            "en": "Both stylish and functional gift options for women interested in technology.",
            "de": "Sowohl stilvolle als auch funktionale Geschenkoptionen für technikaffine Frauen.",
            "ar": "خيارات هدايا أنيقة وعملية للنساء المهتمات بالتكنولوجيا"
        },
        "excerpt": {
            "tr": "Tabletlerden akıllı ev sistemlerine teknolojik hediyeler",
            "en": "Tech gifts from tablets to smart home systems",
            "de": "Technische Geschenke von Tablets bis zu Smart-Home-Systemen",
            "ar": "هدايا تقنية من الأجهزة اللوحية إلى أنظمة المنزل الذكي"
        },
        "category": "gifts_women",
        "image_url": "https://images.unsplash.com/photo-1555421689-d68471e189f2",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.7,
        "tags": ["hediye", "kadın", "teknoloji", "gadget"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE ERKEK - 2
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Hobisi Olan Erkekler İçin Özel Hediye Önerileri",
            "en": "Special Gift Suggestions for Men with Hobbies",
            "de": "Besondere Geschenkvorschläge für Männer mit Hobbys",
            "ar": "اقتراحات هدايا خاصة للرجال الذين لديهم هوايات"
        },
        "content": {
            "tr": "Hobisine değer veren erkekler için özel olarak seçilmiş hediyeler:\n\n**1. Profesyonel Kamera Ekipmanı (₺2000-8000)**\nCanon, Nikon veya Sony markaların mirrorless veya DSLR kameraları, fotoğraf tutkunları için mükemmel. Tripod ve çanta ile birlikte komple set oluşturabilirsiniz.\n\n**2. Outdoor ve Kamp Ekipmanları (₺800-3000)**\nYürüyüş seven erkekler için kaliteli sırt çantası, kamp çadırı veya trekking botları ideal. The North Face, Columbia gibi markalar dayanıklılık sunuyor.\n\n**3. Müzik Ekipmanları (₺1000-5000)**\nGitar, klavye veya profesyonel mikrofonlar, müzikle uğraşan erkekler için vazgeçilmez. Başlangıç veya orta seviye enstrümanlar tercih edilebilir.\n\n**4. Gaming Setup Aksesuarları (₺1500-6000)**\nMekanik klavye, gaming mouse ve kulaklık setleri, oyun oynayan erkekler için ideal. RGB ışıklandırmalı ve ergonomik tasarımlar tercih edilmeli.\n\n**5. Bisiklet Aksesuarları (₺500-2500)**\nBisiklet bilgisayarı, kask, su bidonu ve taşıma çantaları, bisiklet sporunu seven erkekler için pratik hediyeler.",
            "en": "Specially selected gifts for men who value their hobbies.",
            "de": "Speziell ausgewählte Geschenke für Männer, die ihre Hobbys schätzen.",
            "ar": "هدايا مختارة خصيصًا للرجال الذين يقدرون هواياتهم"
        },
        "excerpt": {
            "tr": "Fotoğrafçılıktan outdoor sporlarına hobi odaklı hediyeler",
            "en": "Hobby-focused gifts from photography to outdoor sports",
            "de": "Hobbyorientierte Geschenke von Fotografie bis Outdoor-Sport",
            "ar": "هدايا تركز على الهوايات من التصوير إلى الرياضات الخارجية"
        },
        "category": "gifts_men",
        "image_url": "https://images.unsplash.com/photo-1473496169904-658ba7c44d8a",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.5,
        "tags": ["hediye", "erkek", "hobi", "outdoor"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # HEDİYE ERKEK - 3
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "İş Hayatında Başarılı Erkekler İçin Prestijli Hediyeler",
            "en": "Prestigious Gifts for Successful Men in Business",
            "de": "Prestigeträchtige Geschenke für erfolgreiche Männer im Geschäftsleben",
            "ar": "هدايا مرموقة للرجال الناجحين في مجال الأعمال"
        },
        "content": {
            "tr": "Profesyonel yaşamda başarılı erkekler için kaliteli ve prestijli hediye seçenekleri:\n\n**1. Lüks Dolma Kalem Seti (₺1000-5000)**\nMontblanc, Parker veya Waterman gibi prestijli markaların dolma kalemleri, hem şık hem de fonksiyonel. İmza atmak ve önemli belgeler için ideal.\n\n**2. Deri Evrak Çantası (₺1500-5000)**\nİtalyan derisi çantalar, iş toplantılarında profesyonel bir görünüm sağlar. Laptop bölmesi ve çoklu cepler ile organize kullanım sunuyor.\n\n**3. Premium Kol Düğmeleri (₺400-2000)**\nGümüş, altın veya özel taşlı kol düğmeleri, takım elbise giyen erkekler için şık bir detay. Kişiselleştirilebilir seçenekler de mevcut.\n\n**4. Otomatik Saat (₺3000-15000)**\nRolex, Omega, Tag Heuer gibi lüks saat markaları, hem yatırım hem de prestij. Klasik tasarımlar her zaman tercih edilir.\n\n**5. Executive Masa Seti (₺800-2500)**\nDeri masa altlığı, kalemlik ve kartvizitlik içeren lüks masa setleri, ofis görünümünü profesyonelleştirir.",
            "en": "Quality and prestigious gift options for successful men in professional life.",
            "de": "Qualitativ hochwertige und prestigeträchtige Geschenkoptionen.",
            "ar": "خيارات هدايا عالية الجودة ومرموقة"
        },
        "excerpt": {
            "tr": "Lüks kalemlerden otomatik saatlere prestijli iş hediyel eri",
            "en": "Prestigious business gifts from luxury pens to automatic watches",
            "de": "Prestigeträchtige Geschäftsgeschenke",
            "ar": "هدايا أعمال مرموقة"
        },
        "category": "gifts_men",
        "image_url": "https://images.unsplash.com/photo-1553531087-1ea8baaf29ae",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "rating": 4.8,
        "tags": ["hediye", "erkek", "lüks", "iş", "prestij"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 3
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Baba Oğul ve Kutsal Ruh - Paulo Coelho: Manevi Bir Yolculuk",
            "en": "The Alchemist - Paulo Coelho: A Spiritual Journey",
            "de": "Der Alchemist - Paulo Coelho: Eine spirituelle Reise",
            "ar": "الخيميائي - باولو كويلو: رحلة روحية"
        },
        "content": {
            "tr": "Paulo Coelho'nun bu derin ve düşündürücü eseri, bir çobanın rüyasını gerçekleştirmek için çıktığı yolculuğu anlatıyor. Kitap, kişisel efsaneyi bulma ve hayallerinin peşinden gitme cesaretiyle ilgili evrensel bir hikaye sunuyor.\n\nSantiago adlı genç çobanın Mısır piramitlerine uzanan yolculuğu boyunca karşılaştığı insanlar ve yaşadığı deneyimler, okuyucuya yaşam dersleri veriyor. Her karşılaşma, bir öğreti; her zorluk, bir fırsat olarak anlatılıyor.\n\nKitabın temel mesajları:\n• Kişisel efsanenizi dinleyin ve takip edin\n• Evren, hayallerinizi gerçekleştirmenize yardımcı olur\n• Her şey bir sebepten olur\n• Anı yaşamak ve şimdiki zamana odaklanmak\n\nKimler okumalı? Hayatında dönüm noktasında olan, yeni başlangıçlar arayan veya kendini keşfetme yolculuğundaki herkes. Manevi gelişim ve kişisel dönüşümle ilgilenenler için ideal bir okuma.",
            "en": "This deep and thought-provoking work by Paulo Coelho tells the story of a shepherd's journey to realize his dream.",
            "de": "Dieses tiefgründige und zum Nachdenken anregende Werk von Paulo Coelho erzählt die Geschichte.",
            "ar": "يروي هذا العمل العميق والمثير للتفكير من باولو كويلو قصة"
        },
        "excerpt": {
            "tr": "Hayallerinin peşinden gitme cesareti: Evrensel bir hikaye",
            "en": "The courage to follow your dreams: A universal story",
            "de": "Der Mut, deinen Träumen zu folgen",
            "ar": "الشجاعة لمتابعة أحلامك"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "İlham verici ve motive edici\nKolay okunabilir dil\nEvrensel mesajlar\nKısa ve akıcı\nHer yaşa uygun"
        },
        "cons": {
            "tr": "Fazla idealist bulunabilir\nBazı metaforlar anlaşılması zor\nFelsefik derinlik arayan için yüzeysel"
        },
        "rating": 4.7,
        "tags": ["kitap", "paulo coelho", "manevi", "kişisel gelişim"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 4
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "1984 - George Orwell: Distopik Bir Başyapıt",
            "en": "1984 - George Orwell: A Dystopian Masterpiece",
            "de": "1984 - George Orwell: Ein dystopisches Meisterwerk",
            "ar": "1984 - جورج أورويل: تحفة ديستوبية"
        },
        "content": {
            "tr": "George Orwell'in 1949'da yazdığı '1984', totaliter bir toplumda yaşayan Winston Smith'in hikayesini anlatıyor. Kitap, gözetim, propaganda ve düşünce kontrolünün yer aldığı distopik bir gelecek tasavvuru sunuyor.\n\nBig Brother'ın (Büyük Birader) her şeyi gördüğü, Düşünce Polisi'nin her türlü muhalefeti bastırdığı bir dünyada, Winston'ın özgür düşünce arayışı ve isyanı anlatılıyor. Newspeak (Yenidil), doublethink (çiftdüşün) gibi kavramlar, dilin ve düşüncenin nasıl manipüle edilebileceğini gösteriyor.\n\nGünümüzle bağlantısı: '1984' günümüz dijital gözetim toplumunu öngördüğü için hala son derece güncel. Sosyal medya, veri toplama ve gizlilik konuları kitaptaki temalarla örtüşüyor.\n\nKimler okumalı? Politik sistemleri, özgürlük ve toplum kontrolü üzerine düşünmek isteyen herkes. Klasik edebiyata ilgi duyanlar ve distopya türünü sevenler için vazgeçilmez.",
            "en": "George Orwell's '1984', written in 1949, tells the story of Winston Smith living in a totalitarian society.",
            "de": "George Orwells '1984', geschrieben 1949, erzählt die Geschichte von Winston Smith.",
            "ar": "يروي '1984' لجورج أورويل، المكتوب عام 1949، قصة وينستون سميث"
        },
        "excerpt": {
            "tr": "Totaliter toplum ve özgürlük üzerine uyarıcı distopya",
            "en": "A cautionary dystopia about totalitarian society and freedom",
            "de": "Eine warnende Dystopie über totalitäre Gesellschaft",
            "ar": "ديستوبيا تحذيرية حول المجتمع الشمولي"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1495446815901-a7297e633e8d",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Zamansız ve güncel mesajlar\nDüşündürücü ve uyarıcı\nGüçlü karakter gelişimi\nİyi kurgulanmış dünya\nEdebiyat klasiği"
        },
        "cons": {
            "tr": "Ağır ve kasvetli atmosfer\nBazı bölümler yavaş ilerliyor\nSon kısmı tartışmalı\nUmutsu bir ton"
        },
        "rating": 4.8,
        "tags": ["kitap", "distopya", "george orwell", "klasik"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 5
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "İnce Memed - Yaşar Kemal: Anadolu'nun Epik Hikayesi",
            "en": "Memed, My Hawk - Yaşar Kemal: The Epic Story of Anatolia",
            "de": "Memed, mein Falke - Yaşar Kemal: Die epische Geschichte Anatoliens",
            "ar": "ميميد، صقري - ياشار كمال: القصة الملحمية للأناضول"
        },
        "content": {
            "tr": "Yaşar Kemal'in başyapıtı 'İnce Memed', Çukurova'nın sert topraklarında geçen, haksızlığa ve baskıya karşı verilen mücadelenin hikayesini anlatıyor. Ağalık sisteminin zulmüne karşı ayaklanan İnce Memed'in dağa çıkarak eşkıya olma serüveni, Türk edebiyatının en önemli eserlerinden biri.\n\nKitap, sadece bir isyan hikayesi değil, aynı zamanda Anadolu'nun doğasını, insanlarını ve kültürünü muhteşem bir dille betimliyor. Yaşar Kemal'in dil kullanımı, doğa tasvirleri ve karakter derinliği eseri evrensel bir başyapıt haline getiriyor.\n\nTemel temalar:\n• Adaletsizliğe karşı mücadele\n• Sevgi ve fedakarlık\n• Doğa ve insan ilişkisi\n• Özgürlük arayışı\n\nNeden okunmalı? Türk edebiyatının en güçlü eserlerinden biri olan İnce Memed, hem yerel hem de evrensel değerleri bir arada sunuyor. Nobel Edebiyat Ödülü'ne aday gösterilen Yaşar Kemal'in dil kullanımı ve hikaye anlatıcılığı muhteşem.",
            "en": "Yaşar Kemal's masterpiece 'Memed, My Hawk' tells the story of the struggle against injustice and oppression.",
            "de": "Yaşar Kemals Meisterwerk 'Memed, mein Falke' erzählt die Geschichte des Kampfes gegen Ungerechtigkeit.",
            "ar": "تروي تحفة ياشار كمال 'ميميد، صقري' قصة النضال ضد الظلم"
        },
        "excerpt": {
            "tr": "Adalete ve özgürlüğe uzanan Anadolu destanı",
            "en": "An Anatolian epic reaching for justice and freedom",
            "de": "Ein anatolisches Epos, das nach Gerechtigkeit und Freiheit strebt",
            "ar": "ملحمة أناضولية تصل إلى العدالة والحرية"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1519682337058-a94d519337bc",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Muhteşem dil ve üslup\nGüçlü karakter gelişimi\nAnadolu kültürünü yansıtıyor\nEvrensel temalar\nTürk edebiyatının şaheseri"
        },
        "cons": {
            "tr": "Ağır Anadolu Türkçesi\nYavaş tempolu anlatım\nBazı bölümler uzun\nTarihsel ağa sistemi bilinmeli"
        },
        "rating": 4.9,
        "tags": ["kitap", "türk edebiyatı", "yaşar kemal", "klasik"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
]

print(f"\nAdding {len(additional_posts)} more posts...")
db.blog_posts.insert_many(additional_posts)

print("\n✅ Additional content added successfully!")
print(f"Total posts in database: {db.blog_posts.count_documents({})}")

for category in ["makeup", "skincare", "gifts_women", "gifts_men", "books"]:
    count = db.blog_posts.count_documents({"category": category})
    print(f"  - {category}: {count} posts")
