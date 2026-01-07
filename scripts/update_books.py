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

# Silinecek kitaplar
books_to_delete = [
    "Atomic Habits",
    "Sapiens",
    "İnce Memed"
]

for book_name in books_to_delete:
    book = db.blog_posts.find_one({
        "category": "books",
        "title.tr": {"$regex": book_name}
    }, {"_id": 0})
    
    if book:
        db.blog_posts.delete_one({"post_id": book["post_id"]})
        print(f"✅ Silindi: {book['title']['tr']}")

# Yeni kitaplar
new_books = [
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Yaşamak - Yu Hua: Çin'in Acı Hikayesi",
            "en": "To Live - Yu Hua: China's Bitter Story",
            "de": "Leben! - Yu Hua: Chinas bittere Geschichte",
            "ar": "العيش - يو هوا: قصة الصين المريرة"
        },
        "content": {
            "tr": "Yu Hua'nın 'Yaşamak' romanı, Çin'in 20. yüzyıldaki zorlu dönemlerini bir ailenin gözünden anlatan dokunaklı bir eser. Fugui adlı karakterin yaşam mücadelesi, okuyucuyu hem ağlatıyor hem de yaşama tutunma gücünü hatırlatıyor.\n\nKitap, zengin bir toprak sahibinin oğlu olan Fugui'nin kumarda her şeyini kaybetmesinden başlayarak, iç savaş, büyük atılım ve kültür devrimi gibi tarihi olayların getirdiği acıları anlatıyor. Her kayıp, her zorluğa rağmen yaşamaya devam eden bir insanın hikayesi.\n\nYu Hua'nın sade ama güçlü dili, okuyucuyu derinden etkiliyor. Trajik olaylar birbiri ardına gelirken, Fugui'nin yaşama tutunma iradesi ve dayanıklılığı hayranlık uyandırıyor.\n\nTemel temalar:\n• İnsan dayanıklılığı ve yaşama iradesi\n• Aile bağları ve kayıp\n• Tarihi olayların sıradan insanlar üzerindeki etkisi\n• Acının ve sevinçin iç içe geçmişliği\n\nKimler okumalı? Derin ve düşündürücü romanları sevenler, Çin tarihine ilgi duyanlar ve insanın yaşama gücünü keşfetmek isteyenler için unutulmaz bir okuma deneyimi.",
            "en": "Yu Hua's 'To Live' is a touching work that tells the difficult periods of China's 20th century through the eyes of a family.",
            "de": "Yu Huas 'Leben!' ist ein berührendes Werk, das die schwierigen Zeiten Chinas im 20. Jahrhundert erzählt.",
            "ar": "رواية 'العيش' ليو هوا هي عمل مؤثر يروي الفترات الصعبة في الصين في القرن العشرين"
        },
        "excerpt": {
            "tr": "Acıya ve kayba rağmen yaşama tutunma gücünün hikayesi",
            "en": "The story of the power to hold on to life despite pain and loss",
            "de": "Die Geschichte der Kraft, am Leben festzuhalten trotz Schmerz und Verlust",
            "ar": "قصة قوة التمسك بالحياة رغم الألم والخسارة"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Derinden etkileyen hikaye\nSade ama güçlü dil\nİnsan dayanıklılığını gösteriyor\nTarihi olayları yansıtıyor\nEvrensel temalar"
        },
        "cons": {
            "tr": "Çok trajik ve ağır\nMutlu son arayanlar için uygun değil\nBazı sahneler duygusal olarak zorlu"
        },
        "rating": 4.9,
        "tags": ["kitap", "çin edebiyatı", "yu hua", "dram", "yaşam"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Şeker Portakalı - José Mauro de Vasconcelos: Çocukluk Masumiyeti",
            "en": "My Sweet Orange Tree - José Mauro de Vasconcelos: Childhood Innocence",
            "de": "Mein kleiner Orangenbaum - José Mauro: Kindliche Unschuld",
            "ar": "شجرة البرتقال الحلوة - خوسيه ماورو: براءة الطفولة"
        },
        "content": {
            "tr": "José Mauro de Vasconcelos'un 'Şeker Portakalı' romanı, yoksul bir ailenin beş yaşındaki oğlu Zezé'nin gözünden anlatılan, masumiyetin ve çocukluğun en saf halini yansıtan bir başyapıt. 1968'de yayımlanmasından bu yana dünya çapında milyonlarca okuyucunun kalbine dokunan bir eser.\n\nZezé, küçük bir çocuğun hayal gücü, sevgisi ve yaramazlıklarıyla dolu bir karakter. En yakın arkadaşı ise bahçedeki şeker portakalı ağacı Minguinho. Bu ağaçla konuşmaları, hayalleri ve küçük dünyası, okuyucuyu hem güldürüyor hem de ağlatıyor.\n\nKitap, yoksulluk, aile içi şiddet, sevgi özlemi gibi ağır temaları, bir çocuğun masumiyeti ve umut dolu bakış açısıyla dengeli bir şekilde sunuyor. Zezé'nin yaşadığı acılar ve sevinçler, okuyucuyu derinden etkiliyor.\n\nNeden bu kadar seviliyor? Çocukluğun evrensel duygularını, yoksulluğa rağmen umudun gücünü ve saf sevginin değerini anlatıyor. Her yaştan okuyucu kendinden bir şeyler buluyor bu hikayede.\n\nÖzel not: Duygusal olarak çok yoğun bir okuma deneyimi. Mendil hazırlayın!",
            "en": "José Mauro de Vasconcelos' 'My Sweet Orange Tree' is a masterpiece reflecting childhood innocence through the eyes of five-year-old Zezé.",
            "de": "José Mauro de Vasconcelos' 'Mein kleiner Orangenbaum' ist ein Meisterwerk, das kindliche Unschuld zeigt.",
            "ar": "رواية 'شجرة البرتقال الحلوة' لخوسيه ماورو هي تحفة تعكس براءة الطفولة"
        },
        "excerpt": {
            "tr": "Beş yaşındaki Zezé'nin masumiyeti ve portakal ağacıyla dostluğu",
            "en": "Five-year-old Zezé's innocence and friendship with an orange tree",
            "de": "Die Unschuld des fünfjährigen Zezé und die Freundschaft mit einem Orangenbaum",
            "ar": "براءة زيزيه البالغ من العمر خمس سنوات وصداقته مع شجرة برتقال"
        },
        "category": "books",
        "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570",
        "author_id": admin_user_id,
        "author_name": "Pick & Care Editör",
        "pros": {
            "tr": "Derinden duygusal ve dokunaklı\nÇocukluk masumiyetini yansıtıyor\nKolay ve akıcı dil\nEvrensel temalar\nHer yaşa uygun"
        },
        "cons": {
            "tr": "Çok ağlatıcı\nBazı sahneler çocuklar için ağır\nYoksulluk ve şiddet içeriyor"
        },
        "rating": 4.9,
        "tags": ["kitap", "brezilya edebiyatı", "çocukluk", "dram", "klasik"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    },
    {
        "post_id": f"post_{uuid.uuid4().hex[:12]}",
        "title": {
            "tr": "Kürk Mantolu Madonna - Sabahattin Ali: Aşk ve Özlem",
            "en": "Madonna in a Fur Coat - Sabahattin Ali: Love and Longing",
            "de": "Die Madonna im Pelzmantel - Sabahattin Ali: Liebe und Sehnsucht",
            "ar": "مادونا في معطف الفراء - صباح الدين علي: الحب والشوق"
        },
        "content": {
            "tr": "Sabahattin Ali'nin 'Kürk Mantolu Madonna' romanı, Türk edebiyatının en duygusal ve etkileyici aşk hikayelerinden biri. 1940'larda yazılmış olmasına rağmen günümüzde de büyük ilgi görüyor.\n\nHikaye, içe dönük Raif Efendi'nin Berlin'de tanıştığı ressam Maria Puder'e duyduğu platonik aşkı anlatıyor. İki farklı kültürden gelen, toplum baskısıyla savaşan iki insanın trajik aşk öyküsü.\n\nSabahattin Ali'nin dili sade ama etkileyici. Raif Efendi'nin içsel yalnızlığı, Maria'ya duyduğu tutkulu ama karşılıksız aşk okuyucuyu derinden etkiliyor. Roman, aşk, özgürlük ve toplumsal baskılar üzerine evrensel mesajlar içeriyor.\n\nNeden bu kadar seviliyor? Çoğu okuyucu kendinden bir şeyler buluyor bu karakterlerde. Karşılıksız aşk, yalnızlık ve hayallerin gerçekle çarpışması herkesin yaşayabileceği duygular.\n\nKısa ve akıcı: 200 sayfa civarı, birkaç oturumda bitirebileceğiniz, ancak etkisi uzun süre kalacak bir roman. Türk edebiyatının şaheseri.",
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
        "tags": ["kitap", "türk edebiyatı", "aşk", "sabahattin ali", "klasik"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
]

for book in new_books:
    db.blog_posts.insert_one(book)
    print(f"✅ Eklendi: {book['title']['tr']}")

print(f"\n📚 Toplam kitap sayısı: {db.blog_posts.count_documents({'category': 'books'})}")
