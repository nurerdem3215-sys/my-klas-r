import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import { API } from '../App';
import Navigation from '../components/Navigation';
import { ArrowRight } from 'lucide-react';

const categoryColors = {
  makeup: { bg: 'bg-gradient-to-br from-rose-50 to-white', text: 'text-rose-950', hover: 'hover:shadow-rose-200' },
  skincare: { bg: 'bg-gradient-to-br from-orange-50 via-amber-50 to-white', text: 'text-orange-900', hover: 'hover:shadow-orange-200' },
  gifts_women: { bg: 'bg-gradient-to-br from-pink-50 to-white', text: 'text-pink-950', hover: 'hover:shadow-pink-200' },
  gifts_men: { bg: 'bg-gradient-to-br from-emerald-50 to-white', text: 'text-emerald-950', hover: 'hover:shadow-emerald-200' },
  books: { bg: 'bg-gradient-to-br from-amber-50 to-white', text: 'text-amber-950', hover: 'hover:shadow-amber-200' }
};

const categoryImages = {
  makeup: 'https://images.unsplash.com/photo-1615793685200-5802ff8bbea7',
  skincare: 'https://images.unsplash.com/photo-1765963449601-02d96e3dcfcb',
  gifts_women: 'https://images.unsplash.com/photo-1700045530510-6e03007a8f48',
  gifts_men: 'https://images.unsplash.com/photo-1734973451229-05c311a7f2db',
  books: 'https://images.unsplash.com/photo-1632861116304-b27d2121a59b'
};

function HomePage() {
  const { t, i18n } = useTranslation();
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPosts();
  }, []);

  const fetchPosts = async () => {
    try {
      const response = await axios.get(`${API}/posts?limit=6`);
      setPosts(response.data);
    } catch (error) {
      console.error('Error fetching posts:', error);
    } finally {
      setLoading(false);
    }
  };

  const categories = [
    { key: 'makeup', link: '/category/makeup' },
    { key: 'skincare', link: '/category/skincare' },
    { key: 'gifts_women', link: '/category/gifts_women' },
    { key: 'gifts_men', link: '/category/gifts_men' },
    { key: 'books', link: '/category/books' }
  ];

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <section className="py-24 md:py-32 lg:py-40">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
          <div className="text-center max-w-4xl mx-auto mb-20">
            <h1 className="text-5xl md:text-7xl font-serif tracking-tight leading-tight mb-6" data-testid="hero-title">
              {t('home.hero')}
            </h1>
            <p className="text-lg md:text-xl leading-relaxed text-muted-foreground" data-testid="hero-subtitle">
              {t('home.subtitle')}
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-4 gap-6 md:gap-8" data-testid="category-grid">
            {categories.map((cat, idx) => {
              const colors = categoryColors[cat.key];
              return (
                <Link
                  key={cat.key}
                  to={cat.link}
                  className={`group relative overflow-hidden rounded-2xl ${colors.bg} ${colors.hover} border border-border/40 transition-all duration-500 hover:-translate-y-1 hover:shadow-xl ${
                    idx === 0 ? 'md:col-span-2 md:row-span-2' : ''
                  }`}
                  data-testid={`category-card-${cat.key}`}
                >
                  <div className="aspect-square md:aspect-auto h-full p-8 flex flex-col justify-end relative">
                    <div className="absolute inset-0 opacity-20">
                      <img
                        src={categoryImages[cat.key]}
                        alt={t(`categories.${cat.key}`)}
                        className="w-full h-full object-cover"
                      />
                    </div>
                    <div className="relative z-10">
                      <h3 className={`text-2xl md:text-3xl font-serif ${colors.text} mb-2`}>
                        {t(`categories.${cat.key}`)}
                      </h3>
                      <div className="flex items-center gap-2 text-sm font-medium opacity-70">
                        <span>{t('home.exploreCategories')}</span>
                        <ArrowRight className="h-4 w-4 group-hover:translate-x-1 transition-transform" />
                      </div>
                    </div>
                  </div>
                </Link>
              );
            })}
          </div>
        </div>
      </section>

      {!loading && posts.length > 0 && (
        <section className="py-16 md:py-24">
          <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
            <h2 className="text-3xl md:text-5xl font-serif tracking-tight mb-12">{t('home.latestPosts')}</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
              {posts.slice(0, 6).map((post) => (
                <Link
                  key={post.post_id}
                  to={`/post/${post.post_id}`}
                  className="group relative overflow-hidden rounded-2xl bg-white border border-border/50 hover:shadow-xl transition-all duration-500 hover:-translate-y-1"
                  data-testid={`post-card-${post.post_id}`}
                >
                  <div className="aspect-video overflow-hidden">
                    <img
                      src={post.image_url}
                      alt={post.title[i18n.language] || post.title.en}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                    />
                  </div>
                  <div className="p-6">
                    <h3 className="text-xl font-serif mb-2 line-clamp-2">{post.title[i18n.language] || post.title.en}</h3>
                    <p className="text-sm text-muted-foreground line-clamp-2">{post.excerpt[i18n.language] || post.excerpt.en}</p>
                  </div>
                </Link>
              ))}
            </div>
          </div>
        </section>
      )}
    </div>
  );
}

export default HomePage;