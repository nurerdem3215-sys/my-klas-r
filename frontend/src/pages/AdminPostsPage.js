import { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import { API } from '../App';
import Navigation from '../components/Navigation';
import { Button } from '@/components/ui/button';
import { toast } from 'sonner';
import { Plus, Edit, Trash } from 'lucide-react';

function AdminPostsPage() {
  const { t, i18n } = useTranslation();
  const navigate = useNavigate();
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPosts();
  }, []);

  const fetchPosts = async () => {
    try {
      const response = await axios.get(`${API}/posts?limit=100`);
      setPosts(response.data);
    } catch (error) {
      console.error('Error fetching posts:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (postId) => {
    if (!window.confirm('Are you sure you want to delete this post?')) return;

    try {
      await axios.delete(`${API}/admin/posts/${postId}`, { withCredentials: true });
      setPosts(posts.filter(p => p.post_id !== postId));
      toast.success('Post deleted successfully');
    } catch (error) {
      toast.error('Failed to delete post');
    }
  };

  const currentLang = i18n.language;

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <div className="py-16 md:py-24">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
          <div className="flex items-center justify-between mb-12">
            <h1 className="text-4xl md:text-6xl font-serif tracking-tight leading-tight" data-testid="admin-posts-title">
              {t('admin.posts')}
            </h1>
            <Button onClick={() => navigate('/admin/posts/new')} className="rounded-full gap-2" data-testid="new-post-btn">
              <Plus className="h-4 w-4" />
              {t('admin.newPost')}
            </Button>
          </div>

          {loading ? (
            <div className="text-center py-20">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-orange-400 mx-auto"></div>
            </div>
          ) : (
            <div className="space-y-4" data-testid="posts-list">
              {posts.map((post) => (
                <div
                  key={post.post_id}
                  className="bg-white rounded-xl p-6 border border-border/50 flex items-center justify-between"
                  data-testid={`post-item-${post.post_id}`}
                >
                  <div className="flex items-center gap-4 flex-1">
                    <img
                      src={post.image_url}
                      alt={post.title[currentLang] || post.title.en}
                      className="w-20 h-20 object-cover rounded-lg"
                    />
                    <div>
                      <h3 className="text-lg font-serif">{post.title[currentLang] || post.title.en}</h3>
                      <p className="text-sm text-muted-foreground capitalize">{post.category.replace('_', ' ')}</p>
                    </div>
                  </div>
                  <div className="flex gap-2">
                    <Button
                      variant="ghost"
                      size="icon"
                      onClick={() => navigate(`/admin/posts/${post.post_id}/edit`)}
                      data-testid={`edit-post-${post.post_id}`}
                    >
                      <Edit className="h-4 w-4" />
                    </Button>
                    <Button
                      variant="ghost"
                      size="icon"
                      onClick={() => handleDelete(post.post_id)}
                      data-testid={`delete-post-${post.post_id}`}
                    >
                      <Trash className="h-4 w-4 text-rose-500" />
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default AdminPostsPage;