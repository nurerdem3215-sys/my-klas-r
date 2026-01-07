import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import { API } from '../App';
import Navigation from '../components/Navigation';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { toast } from 'sonner';

function AdminPostFormPage() {
  const { postId } = useParams();
  const { t } = useTranslation();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [formData, setFormData] = useState({
    title_tr: '',
    title_en: '',
    title_de: '',
    title_ar: '',
    content_tr: '',
    content_en: '',
    content_de: '',
    content_ar: '',
    excerpt_tr: '',
    excerpt_en: '',
    excerpt_de: '',
    excerpt_ar: '',
    category: 'makeup',
    image_url: '',
    pros_en: '',
    cons_en: '',
    rating: '',
    tags: '',
    affiliate_amazon: '',
    affiliate_sephora: '',
    affiliate_ulta: '',
    affiliate_trendyol: '',
    affiliate_hepsiburada: ''
  });

  useEffect(() => {
    if (postId) {
      fetchPost();
    }
  }, [postId]);

  const fetchPost = async () => {
    try {
      const response = await axios.get(`${API}/posts/${postId}`);
      const post = response.data;
      setFormData({
        title_tr: post.title.tr || '',
        title_en: post.title.en || '',
        title_de: post.title.de || '',
        title_ar: post.title.ar || '',
        content_tr: post.content.tr || '',
        content_en: post.content.en || '',
        content_de: post.content.de || '',
        content_ar: post.content.ar || '',
        excerpt_tr: post.excerpt.tr || '',
        excerpt_en: post.excerpt.en || '',
        excerpt_de: post.excerpt.de || '',
        excerpt_ar: post.excerpt.ar || '',
        category: post.category,
        image_url: post.image_url,
        pros_en: post.pros?.en || '',
        cons_en: post.cons?.en || '',
        rating: post.rating || '',
        tags: post.tags.join(', '),
        affiliate_amazon: post.affiliate_links?.amazon || '',
        affiliate_sephora: post.affiliate_links?.sephora || '',
        affiliate_ulta: post.affiliate_links?.ulta || '',
        affiliate_trendyol: post.affiliate_links?.trendyol || '',
        affiliate_hepsiburada: post.affiliate_links?.hepsiburada || ''
      });
    } catch (error) {
      console.error('Error fetching post:', error);
      toast.error('Failed to load post');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    const payload = {
      title: {
        tr: formData.title_tr,
        en: formData.title_en,
        de: formData.title_de,
        ar: formData.title_ar
      },
      content: {
        tr: formData.content_tr,
        en: formData.content_en,
        de: formData.content_de,
        ar: formData.content_ar
      },
      excerpt: {
        tr: formData.excerpt_tr,
        en: formData.excerpt_en,
        de: formData.excerpt_de,
        ar: formData.excerpt_ar
      },
      category: formData.category,
      image_url: formData.image_url,
      pros: formData.pros_en ? { en: formData.pros_en } : null,
      cons: formData.cons_en ? { en: formData.cons_en } : null,
      rating: formData.rating ? parseFloat(formData.rating) : null,
      tags: formData.tags.split(',').map(t => t.trim()).filter(t => t),
      affiliate_links: {
        amazon: formData.affiliate_amazon || null,
        sephora: formData.affiliate_sephora || null,
        ulta: formData.affiliate_ulta || null,
        trendyol: formData.affiliate_trendyol || null,
        hepsiburada: formData.affiliate_hepsiburada || null
      }
    };

    try {
      if (postId) {
        await axios.put(`${API}/admin/posts/${postId}`, payload, { withCredentials: true });
        toast.success('Post updated successfully');
      } else {
        await axios.post(`${API}/admin/posts`, payload, { withCredentials: true });
        toast.success('Post created successfully');
      }
      navigate('/admin/posts');
    } catch (error) {
      toast.error('Failed to save post');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (field, value) => {
    setFormData({ ...formData, [field]: value });
  };

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <div className="py-16 md:py-24">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-4xl">
          <h1 className="text-4xl md:text-6xl font-serif tracking-tight leading-tight mb-12" data-testid="form-title">
            {postId ? t('admin.editPost') : t('admin.newPost')}
          </h1>

          <form onSubmit={handleSubmit} className="space-y-8 bg-white rounded-2xl p-8 border border-border/50">
            <div>
              <Label>{t('admin.category')}</Label>
              <Select value={formData.category} onValueChange={(value) => handleChange('category', value)}>
                <SelectTrigger className="mt-1" data-testid="category-select">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="makeup">Makeup</SelectItem>
                  <SelectItem value="skincare">Skincare</SelectItem>
                  <SelectItem value="gifts_women">Gifts (Women)</SelectItem>
                  <SelectItem value="gifts_men">Gifts (Men)</SelectItem>
                  <SelectItem value="books">Books</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div>
              <Label>{t('admin.image')}</Label>
              <Input
                value={formData.image_url}
                onChange={(e) => handleChange('image_url', e.target.value)}
                required
                className="mt-1"
                data-testid="image-url-input"
              />
            </div>

            <div className="space-y-4">
              <h3 className="text-xl font-serif">Title (All Languages)</h3>
              <div>
                <Label>English</Label>
                <Input
                  value={formData.title_en}
                  onChange={(e) => handleChange('title_en', e.target.value)}
                  required
                  className="mt-1"
                  data-testid="title-en-input"
                />
              </div>
              <div>
                <Label>Türkçe</Label>
                <Input
                  value={formData.title_tr}
                  onChange={(e) => handleChange('title_tr', e.target.value)}
                  className="mt-1"
                  data-testid="title-tr-input"
                />
              </div>
            </div>

            <div className="space-y-4">
              <h3 className="text-xl font-serif">Excerpt (English)</h3>
              <Textarea
                value={formData.excerpt_en}
                onChange={(e) => handleChange('excerpt_en', e.target.value)}
                required
                rows={2}
                data-testid="excerpt-en-input"
              />
            </div>

            <div className="space-y-4">
              <h3 className="text-xl font-serif">Content (English)</h3>
              <Textarea
                value={formData.content_en}
                onChange={(e) => handleChange('content_en', e.target.value)}
                required
                rows={8}
                data-testid="content-en-input"
              />
            </div>

            <div className="grid md:grid-cols-2 gap-4">
              <div>
                <Label>Pros (Optional)</Label>
                <Textarea
                  value={formData.pros_en}
                  onChange={(e) => handleChange('pros_en', e.target.value)}
                  rows={4}
                  className="mt-1"
                  data-testid="pros-input"
                />
              </div>
              <div>
                <Label>Cons (Optional)</Label>
                <Textarea
                  value={formData.cons_en}
                  onChange={(e) => handleChange('cons_en', e.target.value)}
                  rows={4}
                  className="mt-1"
                  data-testid="cons-input"
                />
              </div>
            </div>

            <div>
              <Label>Rating (1-5, Optional)</Label>
              <Input
                type="number"
                step="0.1"
                min="1"
                max="5"
                value={formData.rating}
                onChange={(e) => handleChange('rating', e.target.value)}
                className="mt-1"
                data-testid="rating-input"
              />
            </div>

            <div>
              <Label>{t('admin.tags')} (comma-separated)</Label>
              <Input
                value={formData.tags}
                onChange={(e) => handleChange('tags', e.target.value)}
                placeholder="beauty, skincare, trending"
                className="mt-1"
                data-testid="tags-input"
              />
            </div>

            {/* Affiliate Links Section */}
            <div className="border-t pt-8 mt-8">
              <h3 className="text-xl font-serif mb-4">Affiliate Links (Opsiyonel)</h3>
              <p className="text-sm text-muted-foreground mb-6">
                Ürün satın alma linkleri ekleyin. Boş bırakılan alanlar gösterilmeyecektir.
              </p>
              <div className="space-y-4">
                <div>
                  <Label>Amazon Associates Link</Label>
                  <Input
                    value={formData.affiliate_amazon}
                    onChange={(e) => handleChange('affiliate_amazon', e.target.value)}
                    placeholder="https://amazon.com/..."
                    className="mt-1"
                    data-testid="affiliate-amazon-input"
                  />
                </div>
                <div>
                  <Label>Sephora Affiliate Link</Label>
                  <Input
                    value={formData.affiliate_sephora}
                    onChange={(e) => handleChange('affiliate_sephora', e.target.value)}
                    placeholder="https://sephora.com/..."
                    className="mt-1"
                    data-testid="affiliate-sephora-input"
                  />
                </div>
                <div>
                  <Label>Ulta Beauty Link</Label>
                  <Input
                    value={formData.affiliate_ulta}
                    onChange={(e) => handleChange('affiliate_ulta', e.target.value)}
                    placeholder="https://ulta.com/..."
                    className="mt-1"
                    data-testid="affiliate-ulta-input"
                  />
                </div>
                <div>
                  <Label>Trendyol Partner Link</Label>
                  <Input
                    value={formData.affiliate_trendyol}
                    onChange={(e) => handleChange('affiliate_trendyol', e.target.value)}
                    placeholder="https://trendyol.com/..."
                    className="mt-1"
                    data-testid="affiliate-trendyol-input"
                  />
                </div>
                <div>
                  <Label>Hepsiburada Affiliate Link</Label>
                  <Input
                    value={formData.affiliate_hepsiburada}
                    onChange={(e) => handleChange('affiliate_hepsiburada', e.target.value)}
                    placeholder="https://hepsiburada.com/..."
                    className="mt-1"
                    data-testid="affiliate-hepsiburada-input"
                  />
                </div>
              </div>
            </div>

            <div className="flex gap-4">
              <Button type="submit" disabled={loading} className="rounded-full" data-testid="save-btn">
                {loading ? 'Saving...' : t('admin.save')}
              </Button>
              <Button
                type="button"
                variant="outline"
                onClick={() => navigate('/admin/posts')}
                className="rounded-full"
                data-testid="cancel-btn"
              >
                {t('admin.cancel')}
              </Button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}

export default AdminPostFormPage;