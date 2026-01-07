import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import Navigation from '../components/Navigation';
import { Button } from '@/components/ui/button';
import { FileText, Settings } from 'lucide-react';

function AdminPage() {
  const { t } = useTranslation();

  return (
    <div className="min-h-screen bg-[#faf9f6]">
      <Navigation />

      <div className="py-16 md:py-24">
        <div className="container mx-auto px-4 md:px-6 lg:px-8 max-w-7xl">
          <h1 className="text-4xl md:text-6xl font-serif tracking-tight leading-tight mb-12" data-testid="admin-title">
            {t('admin.title')}
          </h1>

          <div className="grid md:grid-cols-2 gap-6">
            <Link
              to="/admin/posts"
              className="group bg-white rounded-2xl p-8 border border-border/50 hover:shadow-xl transition-all duration-300 hover:-translate-y-1"
              data-testid="admin-posts-link"
            >
              <FileText className="h-12 w-12 text-stone-500 mb-4" />
              <h2 className="text-2xl font-serif mb-2">{t('admin.posts')}</h2>
              <p className="text-muted-foreground">Manage blog posts and product reviews</p>
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}

export default AdminPage;