import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import { API } from '../App';
import Navigation from '../components/Navigation';
import { ArrowRight } from 'lucide-react';

const categoryColors = {
  makeup: { gradient: 'from-rose-50 to-white', accent: 'rose-500', text: 'rose-950' },
  skincare: { gradient: 'from-orange-50 via-amber-50 to-white', accent: 'orange-400', text: 'orange-900' },
  gifts_women: { gradient: 'from-pink-50 to-white', accent: 'pink-400', text: 'pink-950' },
  gifts_men: { gradient: 'from-emerald-50 to-white', accent: 'emerald-600', text: 'emerald-950' },
  books: { gradient: 'from-amber-50 to-white', accent: 'amber-700', text: 'amber-950' }
};

function CategoryPage() {
  const { category } = useParams();
  const { t, i18n } = useTranslation();
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const colors = categoryColors[category] || categoryColors.makeup;

  useEffect(() => {
    fetchPosts();
  }, [category]);

  const fetchPosts = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`${API}/posts?category=${category}`);
      setPosts(response.data);
    } catch (error) {
      console.error('Error fetching posts:', error);
    } finally {
      setLoading(false);
    }
  };

  const currentLang = i18n.language;

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <section className={`py-24 md:py-32 bg-gradient-to-br ${colors.gradient}`}>
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
          <h1 className={`text-5xl md:text-7xl font-serif tracking-tight leading-tight text-${colors.text}`} data-testid="category-title">
            {t(`categories.${category}`)}
          </h1>
        </div>
      </section>

      <section className="py-16 md:py-24">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
          {loading ? (
            <div className="text-center py-20">
              <div className={`animate-spin rounded-full h-12 w-12 border-b-2 border-${colors.accent} mx-auto`}></div>
            </div>
          ) : posts.length === 0 ? (
            <div className="text-center py-20">
              <p className="text-lg text-muted-foreground">No posts found in this category.</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8" data-testid="posts-grid">
              {posts.map((post) => (
                <Link
                  key={post.post_id}
                  to={`/post/${post.post_id}`}
                  className="group relative overflow-hidden rounded-2xl bg-white border border-border/50 hover:shadow-xl transition-all duration-500 hover:-translate-y-1"
                  data-testid={`post-card-${post.post_id}`}
                >
                  <div className="aspect-video overflow-hidden">
                    <img
                      src={post.image_url}
                      alt={post.title[currentLang] || post.title.en}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                    />
                  </div>
                  <div className="p-6">
                    {post.rating && (
                      <div className={`inline-flex items-center gap-1 text-sm font-medium text-${colors.accent} mb-2`}>
                        <span>★</span>
                        <span>{post.rating.toFixed(1)}</span>
                      </div>
                    )}
                    <h3 className="text-xl font-serif mb-2 line-clamp-2">
                      {post.title[currentLang] || post.title.en}
                    </h3>
                    <p className="text-sm text-muted-foreground line-clamp-2 mb-4">
                      {post.excerpt[currentLang] || post.excerpt.en}
                    </p>
                    <div className="flex items-center gap-2 text-sm font-medium text-muted-foreground group-hover:text-foreground transition-colors">
                      <span>{t('post.readMore')}</span>
                      <ArrowRight className="h-4 w-4 group-hover:translate-x-1 transition-transform" />
                    </div>
                  </div>
                </Link>
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  );
}

export default CategoryPage;