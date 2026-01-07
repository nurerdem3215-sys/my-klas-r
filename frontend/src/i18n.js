import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

const resources = {
  tr: {
    translation: {
      nav: {
        home: 'Anasayfa',
        makeup: 'Makyaj',
        skincare: 'Cilt Bakımı',
        giftIdeas: 'Hediye Fikirleri',
        giftsWomen: 'Kadın',
        giftsMen: 'Erkek',
        books: 'Kitap Önerileri',
        profile: 'Profil',
        admin: 'Admin',
        login: 'Giriş',
        logout: 'Çıkış'
      },
      home: {
        hero: 'Güzellik ve Yaşam Rehberiniz',
        subtitle: 'Popüler makyaj ürünleri, cilt bakımı, hediye önerileri ve kitap incelemeleri',
        exploreCategories: 'Kategorileri Keşfet',
        latestPosts: 'Son Yazılar'
      },
      categories: {
        makeup: 'Makyaj Ürünleri',
        skincare: 'Cilt Bakımı',
        gifts_women: 'Kadınlar İçin Hediyeler',
        gifts_men: 'Erkekler İçin Hediyeler',
        books: 'Kitap Önerileri'
      },
      post: {
        rating: 'Değerlendirme',
        reviews: 'Yorumlar',
        addReview: 'Yorum Ekle',
        pros: 'Artıları',
        cons: 'Eksileri',
        yourRating: 'Puanınız',
        yourComment: 'Yorumunuz',
        submit: 'Gönder',
        addToFavorites: 'Favorilere Ekle',
        removeFromFavorites: 'Favorilerden Çıkar',
        readMore: 'Devamını Oku',
        buyNow: 'Satın Al',
        availableAt: 'Satın Alabileceğiniz Platformlar',
        disclaimer: '* Bu affiliate linkler üzerinden yapılan alışverişlerden küçük bir komisyon alabiliriz. Bu sizin için ekstra maliyet oluşturmaz.'
      },
      auth: {
        login: 'Giriş Yap',
        register: 'Kayıt Ol',
        email: 'E-posta',
        password: 'Şifre',
        name: 'Ad Soyad',
        orContinueWith: 'veya devam et',
        googleSignIn: 'Google ile Giriş',
        dontHaveAccount: 'Hesabınız yok mu?',
        alreadyHaveAccount: 'Zaten hesabınız var mı?'
      },
      profile: {
        title: 'Profilim',
        favorites: 'Favorilerim',
        myReviews: 'Yorumlarım',
        noFavorites: 'Henüz favori eklemediniz',
        noReviews: 'Henüz yorum yapmadınız'
      },
      admin: {
        title: 'Admin Paneli',
        posts: 'Yazılar',
        newPost: 'Yeni Yazı',
        editPost: 'Yazıyı Düzenle',
        deletePost: 'Sil',
        category: 'Kategori',
        image: 'Görsel URL',
        tags: 'Etiketler',
        save: 'Kaydet',
        cancel: 'İptal'
      }
    }
  },
  en: {
    translation: {
      nav: {
        home: 'Home',
        makeup: 'Makeup',
        skincare: 'Skincare',
        giftIdeas: 'Gift Ideas',
        giftsWomen: 'Women',
        giftsMen: 'Men',
        books: 'Book Picks',
        profile: 'Profile',
        admin: 'Admin',
        login: 'Login',
        logout: 'Logout'
      },
      home: {
        hero: 'Your Beauty & Lifestyle Guide',
        subtitle: 'Popular makeup products, skincare, gift ideas and book reviews',
        exploreCategories: 'Explore Categories',
        latestPosts: 'Latest Posts'
      },
      categories: {
        makeup: 'Makeup Products',
        skincare: 'Skincare',
        gifts_women: 'Gifts for Women',
        gifts_men: 'Gifts for Men',
        books: 'Book Recommendations'
      },
      post: {
        rating: 'Rating',
        reviews: 'Reviews',
        addReview: 'Add Review',
        pros: 'Pros',
        cons: 'Cons',
        yourRating: 'Your Rating',
        yourComment: 'Your Comment',
        submit: 'Submit',
        addToFavorites: 'Add to Favorites',
        removeFromFavorites: 'Remove from Favorites',
        readMore: 'Read More',
        buyNow: 'Buy Now',
        availableAt: 'Available At',
        disclaimer: '* We may earn a small commission from purchases made through these affiliate links at no extra cost to you.'
      },
      auth: {
        login: 'Login',
        register: 'Sign Up',
        email: 'Email',
        password: 'Password',
        name: 'Full Name',
        orContinueWith: 'or continue with',
        googleSignIn: 'Sign in with Google',
        dontHaveAccount: "Don't have an account?",
        alreadyHaveAccount: 'Already have an account?'
      },
      profile: {
        title: 'My Profile',
        favorites: 'My Favorites',
        myReviews: 'My Reviews',
        noFavorites: 'No favorites yet',
        noReviews: 'No reviews yet'
      },
      admin: {
        title: 'Admin Panel',
        posts: 'Posts',
        newPost: 'New Post',
        editPost: 'Edit Post',
        deletePost: 'Delete',
        category: 'Category',
        image: 'Image URL',
        tags: 'Tags',
        save: 'Save',
        cancel: 'Cancel'
      }
    }
  },
  de: {
    translation: {
      nav: {
        home: 'Startseite',
        makeup: 'Make-up',
        skincare: 'Hautpflege',
        giftIdeas: 'Geschenkideen',
        giftsWomen: 'Frauen',
        giftsMen: 'Männer',
        books: 'Buchempfehlungen',
        profile: 'Profil',
        admin: 'Admin',
        login: 'Anmelden',
        logout: 'Abmelden'
      },
      home: {
        hero: 'Ihr Beauty- und Lifestyle-Guide',
        subtitle: 'Beliebte Make-up-Produkte, Hautpflege, Geschenkideen und Buchbesprechungen',
        exploreCategories: 'Kategorien Erkunden',
        latestPosts: 'Neueste Beiträge'
      },
      categories: {
        makeup: 'Make-up-Produkte',
        skincare: 'Hautpflege',
        gifts_women: 'Geschenke für Frauen',
        gifts_men: 'Geschenke für Männer',
        books: 'Buchempfehlungen'
      },
      post: {
        rating: 'Bewertung',
        reviews: 'Bewertungen',
        addReview: 'Bewertung hinzufügen',
        pros: 'Vorteile',
        cons: 'Nachteile',
        yourRating: 'Ihre Bewertung',
        yourComment: 'Ihr Kommentar',
        submit: 'Absenden',
        addToFavorites: 'Zu Favoriten hinzufügen',
        removeFromFavorites: 'Aus Favoriten entfernen',
        readMore: 'Weiterlesen'
      },
      auth: {
        login: 'Anmelden',
        register: 'Registrieren',
        email: 'E-Mail',
        password: 'Passwort',
        name: 'Vollständiger Name',
        orContinueWith: 'oder fortfahren mit',
        googleSignIn: 'Mit Google anmelden',
        dontHaveAccount: 'Noch kein Konto?',
        alreadyHaveAccount: 'Bereits ein Konto?'
      },
      profile: {
        title: 'Mein Profil',
        favorites: 'Meine Favoriten',
        myReviews: 'Meine Bewertungen',
        noFavorites: 'Noch keine Favoriten',
        noReviews: 'Noch keine Bewertungen'
      },
      admin: {
        title: 'Admin-Panel',
        posts: 'Beiträge',
        newPost: 'Neuer Beitrag',
        editPost: 'Beitrag bearbeiten',
        deletePost: 'Löschen',
        category: 'Kategorie',
        image: 'Bild-URL',
        tags: 'Tags',
        save: 'Speichern',
        cancel: 'Abbrechen'
      }
    }
  },
  ar: {
    translation: {
      nav: {
        home: 'الرئيسية',
        makeup: 'المكياج',
        skincare: 'العناية بالبشرة',
        giftIdeas: 'أفكار الهدايا',
        giftsWomen: 'للنساء',
        giftsMen: 'للرجال',
        books: 'توصيات الكتب',
        profile: 'الملف الشخصي',
        admin: 'لوحة التحكم',
        login: 'تسجيل الدخول',
        logout: 'تسجيل الخروج'
      },
      home: {
        hero: 'دليلك للجمال ونمط الحياة',
        subtitle: 'منتجات المكياج الشائعة، العناية بالبشرة، أفكار الهدايا ومراجعات الكتب',
        exploreCategories: 'استكشف الفئات',
        latestPosts: 'أحدث المنشورات'
      },
      categories: {
        makeup: 'منتجات المكياج',
        skincare: 'العناية بالبشرة',
        gifts_women: 'هدايا للنساء',
        gifts_men: 'هدايا للرجال',
        books: 'توصيات الكتب'
      },
      post: {
        rating: 'التقييم',
        reviews: 'المراجعات',
        addReview: 'إضافة مراجعة',
        pros: 'المزايا',
        cons: 'العيوب',
        yourRating: 'تقييمك',
        yourComment: 'تعليقك',
        submit: 'إرسال',
        addToFavorites: 'إضافة إلى المفضلة',
        removeFromFavorites: 'إزالة من المفضلة',
        readMore: 'اقرأ المزيد'
      },
      auth: {
        login: 'تسجيل الدخول',
        register: 'التسجيل',
        email: 'البريد الإلكتروني',
        password: 'كلمة المرور',
        name: 'الاسم الكامل',
        orContinueWith: 'أو تابع مع',
        googleSignIn: 'تسجيل الدخول عبر Google',
        dontHaveAccount: 'ليس لديك حساب؟',
        alreadyHaveAccount: 'لديك حساب بالفعل؟'
      },
      profile: {
        title: 'ملفي الشخصي',
        favorites: 'المفضلة',
        myReviews: 'مراجعاتي',
        noFavorites: 'لا توجد مفضلات بعد',
        noReviews: 'لا توجد مراجعات بعد'
      },
      admin: {
        title: 'لوحة التحكم',
        posts: 'المنشورات',
        newPost: 'منشور جديد',
        editPost: 'تحرير المنشور',
        deletePost: 'حذف',
        category: 'الفئة',
        image: 'رابط الصورة',
        tags: 'الوسوم',
        save: 'حفظ',
        cancel: 'إلغاء'
      }
    }
  }
};

const browserLang = navigator.language.split('-')[0];
const supportedLangs = ['tr', 'en', 'de', 'ar'];
const defaultLang = 'tr'; // Varsayılan dil Türkçe
const savedLang = localStorage.getItem('language') || defaultLang;

i18n
  .use(initReactI18next)
  .init({
    resources,
    lng: savedLang,
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false
    }
  });

export default i18n;