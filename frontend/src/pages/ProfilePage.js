import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import { API } from '../App';
import Navigation from '../components/Navigation';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Heart, MessageSquare } from 'lucide-react';

function ProfilePage() {
  const { t, i18n } = useTranslation();
  const [user, setUser] = useState(null);
  const [favorites, setFavorites] = useState([]);
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [userRes, favRes, postsRes] = await Promise.all([
        axios.get(`${API}/auth/me`, { withCredentials: true }),
        axios.get(`${API}/favorites`, { withCredentials: true }),
        axios.get(`${API}/posts?limit=100`)
      ]);
      setUser(userRes.data);
      setFavorites(favRes.data);
      setPosts(postsRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const favoritePosts = posts.filter(post => favorites.some(fav => fav.post_id === post.post_id));
  const currentLang = i18n.language;

  if (loading) {
    return (
      <div className="min-h-screen bg-[#faf9f6]">
        <Navigation />
        <div className="flex items-center justify-center py-20">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-rose-500"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <div className="py-16 md:py-24">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
          <div className="mb-12">
            <h1 className="text-4xl md:text-6xl font-serif tracking-tight leading-tight mb-2" data-testid="profile-title">
              {t('profile.title')}
            </h1>
            <p className="text-lg text-muted-foreground">{user?.name}</p>
          </div>

          <Tabs defaultValue="favorites" className="w-full">
            <TabsList className="mb-8">
              <TabsTrigger value="favorites" className="gap-2" data-testid="tab-favorites">
                <Heart className="h-4 w-4" />
                {t('profile.favorites')}
              </TabsTrigger>
            </TabsList>

            <TabsContent value="favorites" data-testid="favorites-content">
              {favoritePosts.length === 0 ? (
                <div className="text-center py-20">
                  <Heart className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
                  <p className="text-lg text-muted-foreground">{t('profile.noFavorites')}</p>
                </div>
              ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                  {favoritePosts.map((post) => (
                    <Link
                      key={post.post_id}
                      to={`/post/${post.post_id}`}
                      className="group relative overflow-hidden rounded-2xl bg-white border border-border/50 hover:shadow-xl transition-all duration-500 hover:-translate-y-1"
                      data-testid={`favorite-post-${post.post_id}`}
                    >
                      <div className="aspect-video overflow-hidden">
                        <img
                          src={post.image_url}
                          alt={post.title[currentLang] || post.title.en}
                          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                        />
                      </div>
                      <div className="p-6">
                        <h3 className="text-xl font-serif mb-2 line-clamp-2">
                          {post.title[currentLang] || post.title.en}
                        </h3>
                        <p className="text-sm text-muted-foreground line-clamp-2">
                          {post.excerpt[currentLang] || post.excerpt.en}
                        </p>
                      </div>
                    </Link>
                  ))}
                </div>
              )}
            </TabsContent>
          </Tabs>
        </div>
      </div>
    </div>
  );
}

export default ProfilePage;