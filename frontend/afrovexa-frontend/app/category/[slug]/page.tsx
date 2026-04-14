"use client";

import { useQuery } from '@tanstack/react-query';
import { postApi, categoryApi } from '@/lib/api';
import Link from 'next/link';
import { useParams } from 'next/navigation';
import SEO from '@/components/SEO';

export default function CategoryPage() {
  const params = useParams();
  const slug = params.slug as string;
  
  // Fetch categories
  const { data: categoriesData, isLoading: categoriesLoading } = useQuery({
    queryKey: ['categories'],
    queryFn: () => categoryApi.getAll().then(res => res.data),
  });
  
  // Fetch posts for this category
  const { data: postsData, isLoading: postsLoading } = useQuery({
    queryKey: ['posts', slug],
    queryFn: () => postApi.getAll({ category: slug }).then(res => res.data),
  });
  
  // Ensure we have arrays
  const categories = Array.isArray(categoriesData) ? categoriesData : [];
  const posts = Array.isArray(postsData) ? postsData : postsData?.results || [];
  
  const category = categories.find((c: any) => c.slug === slug);
  
  if (categoriesLoading || postsLoading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="text-gray-500">Loading posts...</div>
      </div>
    );
  }
  
  return (
    <>
      <SEO
        title={category?.name || slug}
        description={category?.description || `Latest ${category?.name || slug} news and updates from Afrovexa`}
        canonicalUrl={`/category/${slug}`}
        type="website"
        tags={[category?.name || slug, 'Africa', 'news']}
      />
      
      <div className="max-w-7xl mx-auto px-4 py-12">
        <div className="mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            {category?.name || slug}
          </h1>
          <p className="text-xl text-gray-600">
            {category?.description || `Latest ${category?.name || slug} news and updates`}
          </p>
        </div>
        
        {posts.length === 0 ? (
          <div className="text-center py-12 bg-gray-50 rounded-lg">
            <p className="text-gray-500">No posts found in this category yet.</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {posts.map((post: any) => (
              <Link href={`/post/${post.slug}`} key={post.id}>
                <div className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition h-full flex flex-col">
                  {post.image_url && (
                    <div className="h-48 overflow-hidden">
                      <img 
                        src={post.image_url} 
                        alt={post.title}
                        className="w-full h-full object-cover hover:scale-105 transition"
                      />
                    </div>
                  )}
                  <div className="p-6 flex-1 flex flex-col">
                    <div className="flex items-center gap-2 mb-3">
                      <span className="text-xs font-semibold text-blue-600 bg-blue-50 px-2 py-1 rounded">
                        {post.category_name}
                      </span>
                      <span className="text-xs text-gray-500">
                        {new Date(post.created_at).toLocaleDateString()}
                      </span>
                    </div>
                    <h2 className="text-xl font-bold text-gray-900 mb-2 line-clamp-2">
                      {post.title}
                    </h2>
                    <p className="text-gray-600 line-clamp-3 flex-1">
                      {post.excerpt || post.content?.substring(0, 150) + '...'}
                    </p>
                    <div className="mt-4 flex items-center justify-between text-sm text-gray-500">
                      <span>By {post.author_name}</span>
                      <span>👁️ {post.views_count} views</span>
                    </div>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </>
  );
}