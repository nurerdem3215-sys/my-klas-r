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

new_posts = [
    # MAKYAJ - 6
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Urban Decay Naked Palette: Nötr Tonların Efsanesi",
            "en": "Urban Decay Naked Palette: The Legend of Neutral Tones",
            "de": "Urban Decay Naked Palette: Die Legende der neutralen Töne",
            "ar": "Urban Decay Naked Palette: أسطورة الألوان المحايدة"
        },
        "content": {
            "tr": "Urban Decay'in ikonik Naked Palette serisi, makyaj dünyasında devrim yaratan ve nötr göz farı paletlerinin standardını belirleyen bir ürün. Özellikle Naked 1, 2 ve 3 modelleri büyük ilgi gördü.\n\nPaletin içinde 12 farklı ton bulunuyor: Mat, saten ve pırıltılı seçenekler. Her ton yüksek pigmentasyona sahip ve kolayca blend ediliyor. Formülü yumuşak ve kadifemsi, göz kapaklarına eşit şekilde yayılıyor.\n\nNeden bu kadar popüler? Naked paletler, hem günlük hem de akşam makyajı için kullanılabilecek çok yönlü tonlar sunuyor. Kahverengi, altın ve bronz tonları her ten rengine uyum sağlıyor.\n\nİçinde kaliteli bir çift uçlu fırça da geliyor. Metal ambalajı şık ve dayanıklı. Ayna da ekstra bir avantaj. Makyaj çantanızda her zaman bulunması gereken bir palet.\n\nKullanım ipuçları: Mat tonları kıvrım çizgisinde kullanın, pırıltılı tonları göz kapağı ortasında uygulayın. Alt göz kapaklarında da kullanılabilir.",
            "en": "Urban Decay's iconic Naked Palette series revolutionized the makeup world and set the standard for neutral eyeshadow palettes.",
            "de": "Die ikonische Naked Palette-Serie von Urban Decay revolutionierte die Make-up-Welt.",
            "ar": "أحدثت سلسلة Naked Palette الشهيرة من Urban Decay ثورة في عالم المكياج"
        },
        "excerpt": {
            "tr": "12 nötr ton ile hem günlük hem de özel günler için mükemmel",
            "en": "Perfect for both daily and special occasions with 12 neutral shades",
            "de": "Perfekt für den Alltag und besondere Anlässe mit 12 neutralen Tönen",
            "ar": "مثالي للأيام العادية والمناسبات الخاصة مع 12 لون محايد"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1512496015851-a90fb38ba796",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "12 çok yönlü nötr ton\nYüksek pigmentasyon\nKolay blend ediliyor\nKaliteli fırça dahil\nDayanıklı metal ambalaj"
        },
        "cons": {
            "tr": "Premium fiyat kategorisi\nBazı tonlar fallout yapabilir\nÇok parlak renkler arayanlar için uygun değil"
        },
        "rating": 4.8,
        "tags": ["makyaj", "göz farı", "palet", "urban decay", "naked"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # MAKYAJ - 7
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Anastasia Beverly Hills Brow Wiz: Mükemmel Kaşlar İçin",
            "en": "Anastasia Beverly Hills Brow Wiz: For Perfect Brows",
            "de": "Anastasia Beverly Hills Brow Wiz: Für perfekte Augenbrauen",
            "ar": "Anastasia Beverly Hills Brow Wiz: للحواجب المثالية"
        },
        "content": {
            "tr": "Anastasia Beverly Hills'in Brow Wiz kaş kalemi, doğal ve dolgun kaşlar elde etmek isteyenler için sektörün en çok tercih edilen ürünlerinden biri. Ultra ince ucu sayesinde tüy tüy çizgiler çekmek mümkün.\n\nFormülü uzun süre kalıcı ve yağa dayanıklı. Kaş bölgesinde dağılmadan gün boyu yerinde kalıyor. Diğer ucunda bulunan fırça ile kaşlarınızı şekillendirebilir ve çizgileri yumuşatabilirsiniz.\n\nRenk seçenekleri çok geniş: 12 farklı ton, sarışından kestane renge kadar her saç rengine uygun. Doğru ton seçimi kaş makyajının en önemli aşaması.\n\nNasıl kullanılır? Kaş formunuza uygun olarak kıl eksikliklerini doldurun. Tüy yönünde kısa çizgilerle uygulayın. Ardından fırça ile tarayıp doğal bir görünüm elde edin.\n\nNeden bu kadar popüler? Çok ince ucu hassas kontrol sağlıyor. Doğal görünüm isteyenler için ideal. Profesyonel makyaj sanatçılarının favorisi.",
            "en": "Anastasia Beverly Hills' Brow Wiz is one of the most preferred products in the industry for those who want natural and full brows.",
            "de": "Der Brow Wiz von Anastasia Beverly Hills ist eines der beliebtesten Produkte der Branche.",
            "ar": "Brow Wiz من Anastasia Beverly Hills هو أحد المنتجات الأكثر تفضيلاً في الصناعة"
        },
        "excerpt": {
            "tr": "Ultra ince uç ile doğal ve dolgun kaşlar",
            "en": "Natural and full brows with ultra-fine tip",
            "de": "Natürliche und volle Augenbrauen mit ultradünner Spitze",
            "ar": "حواجب طبيعية وكاملة بطرف رفيع للغاية"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1457972729786-0411a3b2b626",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Ultra ince uç\n12 farklı renk seçeneği\nUzun süre kalıcı\nDoğal görünüm\nDiğer uçta fırça var"
        },
        "cons": {
            "tr": "Yüksek fiyat\nÇabuk bitiyor\nYanlış ton seçimi kolay yapılabilir"
        },
        "rating": 4.7,
        "tags": ["makyaj", "kaş", "kaş kalemi", "anastasia beverly hills"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # MAKYAJ - 8
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Becca Shimmering Skin Perfector: Işıltılı Cilt Sırrı",
            "en": "Becca Shimmering Skin Perfector: The Secret to Glowing Skin",
            "de": "Becca Shimmering Skin Perfector: Das Geheimnis strahlender Haut",
            "ar": "Becca Shimmering Skin Perfector: سر البشرة المتوهجة"
        },
        "content": {
            "tr": "Becca'nın Shimmering Skin Perfector highlighter'ı, yüz hatlarını vurgulama konusunda sektörün en ikonik ürünlerinden biri. Özellikle 'Champagne Pop' tonu sosyal medyada viral oldu.\n\nKremsi toz formülü, cilde pürüzsüz bir şekilde yayılıyor ve doğal bir ışıltı veriyor. Glitter etkisi yok, sadece içten gelen sağlıklı bir parıltı. Hem solo kullanım hem de fondötenle karıştırarak kullanılabilir.\n\nNerelere uygulanmalı? Elmacık kemikleri, burun sırtı, kaş kemiği altı ve dudak üstü cupid's bow bölgesi. Az miktarla bile etkili, bu yüzden uzun süre kullanılabiliyor.\n\nRenk seçenekleri: Opal (açık tenler), Moonstone (orta tonlar), Champagne Pop (en popüler), Rose Gold ve daha fazlası. Her ten tonuna uygun seçenek mevcut.\n\nMakyaj tamamlayıcı: Highlighter makyajınıza son dokunuş olarak canlılık ve boyut katıyor. Akşam makyajlarında veya özel günlerde vazgeçilmez.",
            "en": "Becca's Shimmering Skin Perfector highlighter is one of the most iconic products in the industry for highlighting facial features.",
            "de": "Der Shimmering Skin Perfector Highlighter von Becca ist eines der ikonischsten Produkte der Branche.",
            "ar": "هايلايتر Shimmering Skin Perfector من Becca هو أحد أكثر المنتجات شهرة"
        },
        "excerpt": {
            "tr": "Elmacık kemiklerinizi aydınlatan doğal ışıltı",
            "en": "Natural glow that illuminates your cheekbones",
            "de": "Natürlicher Glanz, der Ihre Wangenknochen erhellt",
            "ar": "توهج طبيعي يضيء عظام وجنتيك"
        },
        "category": "makeup",
        "image_url": "https://images.unsplash.com/photo-1522338242992-e1a54906a8da",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Kremsi ve pürüzsüz formül\nDoğal ışıltı, glitter yok\nAz kullanımla etkili\nGeniş renk seçeneği\nFondötenle karıştırılabilir"
        },
        "cons": {
            "tr": "Fiyatı yüksek\nÇok yağlı ciltlerde parlak görünüm\nAmbalaj kırılgan"
        },
        "rating": 4.6,
        "tags": ["makyaj", "highlighter", "aydınlatıcı", "becca"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 6
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Suç ve Ceza - Dostoyevski: İnsan Ruhunun Derinlikleri",
            "en": "Crime and Punishment - Dostoevsky: Depths of the Human Soul",
            "de": "Schuld und Sühne - Dostojewski: Tiefen der menschlichen Seele",
            "ar": "الجريمة والعقاب - دوستويفسكي: أعماق الروح البشرية"
        },
        "content": {
            "tr": "Dostoyevski'nin başyapıtı 'Suç ve Ceza', insan psikolojisinin en derin köşelerini araştıran, suçluluk, vicdan ve ahlak üzerine yazılmış bir걸şaheser. Raskolnikov adlı genç bir adamın bir cinayetten sonra yaşadığı psikolojik çöküşü anlatıyor.\n\nKitap, sadece bir suç romanı değil, aynı zamanda felsefi ve psikolojik bir inceleme. 'Olağanüstü insan' teorisi, yoksulluk, ahlak ve toplum eleştirisi gibi derin temalar işleniyor.\n\nKarakter analizi mükemmel: Raskolnikov'un iç dünyası, suçluluk duygusu ve vicdanıyla mücadelesi ustalıkla anlatılıyor. Sonya, Porfiry ve diğer karakterler de çok boyutlu.\n\nNeden okunmalı? 19. yüzyıl Rusya'sının atmosferini hissederken, evrensel insan doğasını keşfediyorsunuz. Dostoyevski'nin psikolojik tahlilleri günümüzde de geçerliliğini koruyor.\n\nZorluk seviyesi: Ağır ve yoğun bir okuma deneyimi. Uzun betimlemeler ve iç monologlar var. Ancak sabırlı okuyucu için unutulmaz bir deneyim sunuyor.",
            "en": "Dostoevsky's masterpiece 'Crime and Punishment' explores the deepest corners of human psychology.",
            "de": "Dostojewskis Meisterwerk 'Schuld und Sühne' erforscht die tiefsten Ecken der menschlichen Psychologie.",
            "ar": "تحفة دوستويفسكي 'الجريمة والعقاب' تستكشف أعمق زوايا علم النفس البشري"
        },
        "excerpt": {
            "tr": "Suçluluk, vicdan ve insan psikolojisi üzerine derin bir inceleme",
            "en": "A deep examination of guilt, conscience, and human psychology",
            "de": "Eine tiefgehende Untersuchung von Schuld, Gewissen und menschlicher Psychologie",
            "ar": "فحص عميق للذنب والضمير وعلم النفس البشري"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Derin psikolojik analiz\nGüçlü karakter gelişimi\nEvrensel temalar\nFelsefi derinlik\nEdebiyat klasiği"
        },
        "cons": {
            "tr": "Ağır ve yoğun okuma\nUzun betimlemeler\nYavaş tempo\nRus isimleri kafa karıştırıcı"
        },
        "rating": 4.8,
        "tags": ["kitap", "klasik", "dostoyevski", "psikoloji", "felsefe"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 7
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Kürk Mantolu Madonna - Sabahattin Ali: Aşk ve Özlem",
            "en": "Madonna in a Fur Coat - Sabahattin Ali: Love and Longing",
            "de": "Die Madonna im Pelzmantel - Sabahattin Ali: Liebe und Sehnsucht",
            "ar": "مادونا في معطف الفراء - صباح الدين علي: الحب والشوق"
        },
        "content": {
            "tr": "Sabahattin Ali'nin 'Kürk Mantolu Madonna' romanı, Türk edebiyatının en duygusal ve etkileyici aşk hikayelerinden biri. 1940'larda yazılmış olmasına rağmen günümüzde de büyük ilgi görüyor.\n\nHikaye, içe dönük Raif Efendi'nin Berlin'de tanıştığı ressam Maria Puder'e duyduğu platonik aşkı anlatıyor. İki farklı kültürden gelen, toplum baskısıyla savaşan iki insanın trajik aşk öyküsü.\n\nSabahattin Ali'nin dili sade ama etkileyici. Raif Efendi'nin içsel yalnızlığı, Maria'ya duyduğu tutkulu ama karşılıksız aşk okuyucuyu derinden etkiliyor. Roman, aşk, özgürlük ve toplumsal baskılar üzerine evrensel mesajlar içeriyor.\n\nNeden bu kadar seviliyor? Çoğu okuyucu kendinden bir şeyler buluyor bu karakterlerde. Karşılıksız aşk, yalnızlık ve hayallerin gerçekle çarpışması herkesin yaşayabileceği duygular.\n\nKısa ve akıcı: 200 sayfa civarı, birkaç oturumda bitirebileceğiniz, ancak etkisi uzun süre kalacak bir roman.",
            "en": "Sabahattin Ali's 'Madonna in a Fur Coat' is one of the most emotional and touching love stories in Turkish literature.",
            "de": "Sabahattin Alis 'Die Madonna im Pelzmantel' ist eine der emotionalsten Liebesgeschichten der türkischen Literatur.",
            "ar": "رواية 'مادونا في معطف الفراء' لصباح الدين علي هي واحدة من أكثر قصص الحب عاطفية"
        },
        "excerpt": {
            "tr": "Berlin'de başlayan, kalplerde biten trajik aşk hikayesi",
            "en": "A tragic love story that starts in Berlin and ends in hearts",
            "de": "Eine tragische Liebesgeschichte, die in Berlin beginnt",
            "ar": "قصة حب مأساوية تبدأ في برلين"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1516979187457-637abb4f9353",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Duygusal ve etkileyici\nSade ve akıcı dil\nKısa ve kolay okunur\nEvrensel aşk teması\nTürk edebiyatının şaheseri"
        },
        "cons": {
            "tr": "Hüzünlü ve melankolik\nMutlu son arayanlar için uygun değil\nBazı sahneler yavaş ilerliyor"
        },
        "rating": 4.9,
        "tags": ["kitap", "türk edebiyatı", "aşk", "sabahattin ali", "roman"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    
    # KİTAP - 8
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Cesur Yeni Dünya - Aldous Huxley: Ütopya mı Distopya mı?",
            "en": "Brave New World - Aldous Huxley: Utopia or Dystopia?",
            "de": "Schöne neue Welt - Aldous Huxley: Utopie oder Dystopie?",
            "ar": "عالم جديد شجاع - ألدوس هكسلي: يوتوبيا أم ديستوبيا؟"
        },
        "content": {
            "tr": "Aldous Huxley'nin 1932'de yazdığı 'Cesur Yeni Dünya', gelecekteki toplumun bilimsel ve teknolojik kontrol altında nasıl şekilleneceğini hayal eden distopik bir roman. '1984' ile birlikte distopya türünün en önemli eseri.\n\nKitap, insanların doğmadan önce genetik olarak sınıflara ayrıldığı, duygularının kimyasal maddelerle kontrol edildiği bir dünya tasavvur ediyor. 'Soma' adlı mutluluk ilacı, toplumsal kontrolün ana aracı.\n\nGünümüzle bağlantısı: Tüketim kültürü, teknolojiye bağımlılık, bireyselliğin kaybı gibi temalar günümüz toplumunu öngörüyor. Sosyal medya, ilaç endüstrisi ve genetik mühendislik tartışmaları kitabı daha da güncel yapıyor.\n\nFelsefik sorular: Mutluluk için özgürlükten vazgeçilmeli mi? Teknoloji insanı daha mı mutlu eder? Bireysellik mi toplumsal düzen mi önemli?\n\nKimler okumalı? Bilim kurgu, felsefe ve toplum eleştirisiyle ilgilenen herkes. Geleceğin dünyasını merak edenler ve teknolojinin etkilerini sorgulayanlar için ideal.",
            "en": "Aldous Huxley's 'Brave New World', written in 1932, is a dystopian novel imagining how future society will be shaped under scientific control.",
            "de": "Aldous Huxleys 'Schöne neue Welt', 1932 geschrieben, ist ein dystopischer Roman.",
            "ar": "رواية 'عالم جديد شجاع' لألدوس هكسلي، المكتوبة عام 1932، هي رواية ديستوبية"
        },
        "excerpt": {
            "tr": "Teknolojik kontrol ve mutluluk arayışı üzerine distopik klasik",
            "en": "A dystopian classic about technological control and the pursuit of happiness",
            "de": "Ein dystopischer Klassiker über technologische Kontrolle",
            "ar": "كلاسيكية ديستوبية حول السيطرة التكنولوجية"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1526243741027-444d633d7365",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Güncel ve öngörücü\nFelsefik derinlik\nAkıcı ve ilgi çekici\nBilim kurgu severler için ideal\nDüşündürücü temalar"
        },
        "cons": {
            "tr": "Bazı bölümler teknik\nKarakter gelişimi sınırlı\nKaranlık atmosfer\nMutlu son yok"
        },
        "rating": 4.7,
        "tags": ["kitap", "distopya", "bilim kurgu", "aldous huxley", "klasik"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
]

db.blog_posts.insert_many(new_posts)
print(f"✅ Added {len(new_posts)} new posts")
print(f"Total posts: {db.blog_posts.count_documents({})}")
print(f"  - makeup: {db.blog_posts.count_documents({'category': 'makeup'})} posts")
print(f"  - books: {db.blog_posts.count_documents({'category': 'books'})} posts")
