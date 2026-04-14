'use client';

import { useQuery } from '@tanstack/react-query';
import { useState } from 'react';
import Link from 'next/link';
import SEO from '@/components/SEO';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

export default function BlogPage() {
  const [selectedCategory, setSelectedCategory] = useState('');
  
  // Fetch blog posts
  const { data: postsData, isLoading: postsLoading } = useQuery({
    queryKey: ['blog', selectedCategory],
    queryFn: async () => {
      const url = selectedCategory 
        ? `${API_BASE_URL}/blog/?category=${selectedCategory}`
        : `${API_BASE_URL}/blog/`;
      const res = await fetch(url);
      return res.json();
    },
  });
  
  // Fetch categories
  const { data: categoriesData, isLoading: categoriesLoading } = useQuery({
    queryKey: ['blog-categories'],
    queryFn: async () => {
      const res = await fetch(`${API_BASE_URL}/blog/categories/`);
      return res.json();
    },
  });
  
  // Ensure we have arrays
  const posts = Array.isArray(postsData) ? postsData : postsData?.results || [];
  const categories = Array.isArray(categoriesData) ? categoriesData : [];
  
  if (postsLoading || categoriesLoading) {
    return (
      <div className="flex justify-center items-center h-96">
        <div className="text-gray-500">Loading blog posts...</div>
      </div>
    );
  }
  
  return (
    <>
      <SEO
        title="Blog"
        description="Evergreen content for African professionals - tech tutorials, startup guides, digital skills, and career advice"
        canonicalUrl="/blog"
        tags={['blog', 'tutorials', 'guides', 'Africa', 'tech']}
      />
      
      <div className="max-w-7xl mx-auto px-4 py-12">
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">Afrovexa Blog</h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Evergreen content to help you grow your skills, build your career, 
            and stay ahead in the digital economy
          </p>
        </div>
        
        {/* Categories Filter */}
        {categories.length > 0 && (
          <div className="flex flex-wrap gap-3 mb-12 justify-center">
            <button
              onClick={() => setSelectedCategory('')}
              className={`px-4 py-2 rounded-full transition ${
                !selectedCategory 
                  ? 'bg-blue-600 text-white' 
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              All
            </button>
            {categories.map((cat: any) => (
              <button
                key={cat.id}
                onClick={() => setSelectedCategory(cat.slug)}
                className={`px-4 py-2 rounded-full transition ${
                  selectedCategory === cat.slug 
                    ? 'bg-blue-600 text-white' 
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                {cat.name}
              </button>
            ))}
          </div>
        )}
        
        {/* Blog Posts Grid */}
        {posts.length === 0 ? (
          <div className="text-center py-12 bg-gray-50 rounded-lg">
            <p className="text-gray-500">No blog posts yet.</p>
            <p className="text-sm text-gray-400 mt-2">Check back soon for tutorials and guides!</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {posts.map((post: any) => (
              <Link href={`/blog/${post.slug}`} key={post.id}>
                <div className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition h-full flex flex-col">
                  {post.featured_image && (
                    <img 
                      src={post.featured_image} 
                      alt={post.title}
                      className="w-full h-48 object-cover"
                    />
                  )}
                  <div className="p-6 flex-1 flex flex-col">
                    <div className="flex items-center gap-2 mb-3">
                      <span className="text-xs text-blue-600 bg-blue-50 px-2 py-1 rounded">
                        {post.category_name}
                      </span>
                      <span className="text-xs text-gray-500">
                        {post.read_time || 5} min read
                      </span>
                    </div>
                    <h2 className="text-xl font-bold text-gray-900 mb-2 line-clamp-2">
                      {post.title}
                    </h2>
                    <p className="text-gray-600 line-clamp-3 flex-1">
                      {post.excerpt || (post.content?.substring(0, 150) + '...')}
                    </p>
                    <div className="mt-4 flex items-center justify-between text-sm text-gray-500">
                      <span>By {post.author_name}</span>
                      <div className="flex items-center gap-3">
                        <span>👁️ {post.views_count || 0}</span>
                        <span>❤️ {post.likes_count || 0}</span>
                      </div>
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