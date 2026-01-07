import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import { API } from '../App';
import Navigation from '../components/Navigation';
import { Button } from '@/components/ui/button';
import { Textarea } from '@/components/ui/textarea';
import { toast } from 'sonner';
import { Heart, Star, Check, X } from 'lucide-react';

function PostDetailPage() {
  const { postId } = useParams();
  const { t, i18n } = useTranslation();
  const navigate = useNavigate();
  const [post, setPost] = useState(null);
  const [reviews, setReviews] = useState([]);
  const [user, setUser] = useState(null);
  const [isFavorite, setIsFavorite] = useState(false);
  const [rating, setRating] = useState(5);
  const [comment, setComment] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
    checkAuth();
  }, [postId]);

  const fetchData = async () => {
    try {
      const [postRes, reviewsRes] = await Promise.all([
        axios.get(`${API}/posts/${postId}`),
        axios.get(`${API}/posts/${postId}/reviews`)
      ]);
      setPost(postRes.data);
      setReviews(reviewsRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
      toast.error('Post not found');
      navigate('/');
    } finally {
      setLoading(false);
    }
  };

  const checkAuth = async () => {
    try {
      const response = await axios.get(`${API}/auth/me`, { withCredentials: true });
      setUser(response.data);
      checkFavorite(response.data.user_id);
    } catch (error) {
      setUser(null);
    }
  };

  const checkFavorite = async (userId) => {
    try {
      const response = await axios.get(`${API}/favorites`, { withCredentials: true });
      const fav = response.data.find(f => f.post_id === postId);
      setIsFavorite(!!fav);
    } catch (error) {
      console.error('Error checking favorite:', error);
    }
  };

  const toggleFavorite = async () => {
    if (!user) {
      toast.error('Please login to add favorites');
      navigate('/login');
      return;
    }

    try {
      if (isFavorite) {
        await axios.delete(`${API}/favorites/${postId}`, { withCredentials: true });
        setIsFavorite(false);
        toast.success('Removed from favorites');
      } else {
        await axios.post(`${API}/favorites?post_id=${postId}`, {}, { withCredentials: true });
        setIsFavorite(true);
        toast.success('Added to favorites');
      }
    } catch (error) {
      toast.error('Failed to update favorite');
    }
  };

  const handleSubmitReview = async (e) => {
    e.preventDefault();
    if (!user) {
      toast.error('Please login to add reviews');
      navigate('/login');
      return;
    }

    try {
      const response = await axios.post(
        `${API}/reviews`,
        { post_id: postId, rating, comment },
        { withCredentials: true }
      );
      setReviews([response.data, ...reviews]);
      setComment('');
      setRating(5);
      toast.success('Review added successfully');
    } catch (error) {
      toast.error('Failed to add review');
    }
  };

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

  if (!post) return null;

  const currentLang = i18n.language;
  const title = post.title[currentLang] || post.title.en;
  const content = post.content[currentLang] || post.content.en;
  const pros = post.pros ? (post.pros[currentLang] || post.pros.en) : null;
  const cons = post.cons ? (post.cons[currentLang] || post.cons.en) : null;

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <article className="py-16 md:py-24">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-4xl">
          <div className="mb-8">
            <img
              src={post.image_url}
              alt={title}
              className="w-full aspect-video object-cover rounded-2xl"
              data-testid="post-image"
            />
          </div>

          <div className="flex items-center justify-between mb-6">
            <div>
              {post.rating && (
                <div className="flex items-center gap-2 text-amber-500 mb-2" data-testid="post-rating">
                  {[...Array(5)].map((_, i) => (
                    <Star key={i} className={`h-5 w-5 ${i < Math.floor(post.rating) ? 'fill-current' : ''}`} />
                  ))}
                  <span className="text-foreground font-medium ml-2">{post.rating.toFixed(1)}</span>
                </div>
              )}
              <h1 className="text-4xl md:text-6xl font-serif tracking-tight leading-tight" data-testid="post-title">
                {title}
              </h1>
            </div>
            <Button
              variant="ghost"
              size="icon"
              onClick={toggleFavorite}
              className="rounded-full"
              data-testid="favorite-btn"
            >
              <Heart className={`h-6 w-6 ${isFavorite ? 'fill-rose-500 text-rose-500' : ''}`} />
            </Button>
          </div>

          <div className="prose prose-lg max-w-none mb-12" data-testid="post-content">
            {content.split('---').map((section, idx) => {
              // Her section'ı paragraf olarak render et
              return (
                <div key={idx} className={idx > 0 ? 'mt-8 pt-8 border-t border-border/30' : ''}>
                  {section.split('\n\n').map((paragraph, pIdx) => {
                    // Bold başlıkları (** ile başlayanlar) özel işle
                    if (paragraph.trim().startsWith('**')) {
                      const parts = paragraph.match(/\*\*(.+?)\*\*(.*)/s);
                      if (parts) {
                        return (
                          <div key={pIdx} className="mb-6">
                            <h3 className="text-xl font-bold text-foreground mb-3">{parts[1]}</h3>
                            {parts[2] && <p className="text-lg leading-relaxed text-foreground/80">{parts[2].trim()}</p>}
                          </div>
                        );
                      }
                    }
                    // Normal paragraflar
                    return paragraph.trim() ? (
                      <p key={pIdx} className="text-lg leading-relaxed text-foreground/80 mb-4">
                        {paragraph}
                      </p>
                    ) : null;
                  })}
                </div>
              );
            })}
          </div>

          {(pros || cons) && (
            <div className="grid md:grid-cols-2 gap-6 mb-12">
              {pros && (
                <div className="bg-emerald-50 rounded-xl p-6 border border-emerald-200" data-testid="post-pros">
                  <h3 className="text-xl font-serif text-emerald-950 mb-4 flex items-center gap-2">
                    <Check className="h-5 w-5" />
                    {t('post.pros')}
                  </h3>
                  <ul className="space-y-2">
                    {pros.split('\n').filter(p => p.trim()).map((pro, idx) => (
                      <li key={idx} className="text-emerald-900">{pro}</li>
                    ))}
                  </ul>
                </div>
              )}
              {cons && (
                <div className="bg-rose-50 rounded-xl p-6 border border-rose-200" data-testid="post-cons">
                  <h3 className="text-xl font-serif text-rose-950 mb-4 flex items-center gap-2">
                    <X className="h-5 w-5" />
                    {t('post.cons')}
                  </h3>
                  <ul className="space-y-2">
                    {cons.split('\n').filter(c => c.trim()).map((con, idx) => (
                      <li key={idx} className="text-rose-900">{con}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}

          <section className="mb-12">
            <h2 className="text-3xl font-serif mb-6" data-testid="reviews-section">{t('post.reviews')} ({reviews.length})</h2>

            {user && (
              <form onSubmit={handleSubmitReview} className="bg-white rounded-xl p-6 border border-border/50 mb-8" data-testid="review-form">
                <h3 className="text-xl font-serif mb-4">{t('post.addReview')}</h3>
                <div className="mb-4">
                  <label className="block text-sm font-medium mb-2">{t('post.yourRating')}</label>
                  <div className="flex gap-2">
                    {[1, 2, 3, 4, 5].map((value) => (
                      <button
                        key={value}
                        type="button"
                        onClick={() => setRating(value)}
                        className="focus:outline-none"
                        data-testid={`rating-star-${value}`}
                      >
                        <Star className={`h-6 w-6 ${value <= rating ? 'fill-amber-500 text-amber-500' : 'text-gray-300'}`} />
                      </button>
                    ))}
                  </div>
                </div>
                <div className="mb-4">
                  <label className="block text-sm font-medium mb-2">{t('post.yourComment')}</label>
                  <Textarea
                    value={comment}
                    onChange={(e) => setComment(e.target.value)}
                    required
                    rows={4}
                    data-testid="review-comment-input"
                  />
                </div>
                <Button type="submit" className="rounded-full" data-testid="review-submit-btn">
                  {t('post.submit')}
                </Button>
              </form>
            )}

            <div className="space-y-4" data-testid="reviews-list">
              {reviews.map((review) => (
                <div key={review.review_id} className="bg-white rounded-xl p-6 border border-border/50" data-testid={`review-${review.review_id}`}>
                  <div className="flex items-center justify-between mb-2">
                    <span className="font-medium">{review.user_name}</span>
                    <div className="flex items-center gap-1 text-amber-500">
                      {[...Array(review.rating)].map((_, i) => (
                        <Star key={i} className="h-4 w-4 fill-current" />
                      ))}
                    </div>
                  </div>
                  <p className="text-muted-foreground">{review.comment}</p>
                </div>
              ))}
            </div>
          </section>
        </div>
      </article>
    </div>
  );
}

export default PostDetailPage;