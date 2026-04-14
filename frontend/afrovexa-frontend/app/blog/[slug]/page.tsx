'use client';

import { useQuery } from '@tanstack/react-query';
import { useParams } from 'next/navigation';
import Link from 'next/link';
import SEO from '@/components/SEO';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

export default function BlogPostPage() {
  const params = useParams();
  const slug = params.slug as string;
  
  const { data: post, isLoading } = useQuery({
    queryKey: ['blog-post', slug],
    queryFn: async () => {
      const res = await fetch(`${API_BASE_URL}/blog/${slug}/`);
      if (!res.ok) throw new Error('Post not found');
      return res.json();
    },
  });
  
  const { data: relatedPosts } = useQuery({
    queryKey: ['related-posts', post?.category],
    enabled: !!post,
    queryFn: async () => {
      const res = await fetch(`${API_BASE_URL}/blog/?category=${post.category_slug || post.category}`);
      const data = await res.json();
      const posts = Array.isArray(data) ? data : data.results || [];
      return posts.filter((p: any) => p.slug !== slug).slice(0, 3);
    },
  });
  
  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-96">
        <div className="text-gray-500">Loading blog post...</div>
      </div>
    );
  }
  
  if (!post) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-12 text-center">
        <h1 className="text-2xl font-bold text-gray-900">Post not found</h1>
        <Link href="/blog" className="text-blue-600 hover:underline mt-4 inline-block">
          ← Back to blog
        </Link>
      </div>
    );
  }
  
  return (
    <>
      <SEO
        title={post.seo_title || post.title}
        description={post.seo_description || post.excerpt || post.content?.substring(0, 160)}
        canonicalUrl={`/blog/${post.slug}`}
        image={post.featured_image}
        publishedTime={post.published_at}
        author={post.author_name}
        tags={post.tags?.split(',')}
        type="article"
      />
      
      <article className="max-w-4xl mx-auto px-4 py-12">
        <Link href="/blog" className="text-blue-600 hover:underline mb-6 inline-block">
          ← Back to blog
        </Link>
        
        <header className="mb-8">
          <div className="flex items-center gap-2 mb-4">
            <span className="text-sm text-blue-600 bg-blue-50 px-3 py-1 rounded-full">
              {post.category_name}
            </span>
            <span className="text-sm text-gray-500">
              {post.read_time || 5} min read
            </span>
          </div>
          <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
            {post.title}
          </h1>
          <div className="flex items-center justify-between text-gray-600">
            <div className="flex items-center gap-2">
              <span>By {post.author_name}</span>
              <span>•</span>
              <span>{post.published_at ? new Date(post.published_at).toLocaleDateString() : 'Recent'}</span>
            </div>
            <div className="flex items-center gap-4">
              <span>👁️ {post.views_count || 0} views</span>
              <button className="hover:text-red-500 transition">
                ❤️ {post.likes_count || 0}
              </button>
            </div>
          </div>
        </header>
        
        {post.featured_image && (
          <div className="mb-8 rounded-lg overflow-hidden">
            <img 
              src={post.featured_image} 
              alt={post.image_alt_text || post.title}
              className="w-full h-auto object-cover"
            />
          </div>
        )}
        
        <div 
          className="prose prose-lg max-w-none"
          dangerouslySetInnerHTML={{ __html: post.content }}
        />
        
        {post.tags && (
          <div className="mt-8 pt-6 border-t">
            <h3 className="text-sm font-semibold text-gray-900 mb-2">Topics:</h3>
            <div className="flex flex-wrap gap-2">
              {post.tags.split(',').map((tag: string) => (
                <Link
                  key={tag}
                  href={`/blog?tag=${tag.trim()}`}
                  className="text-sm bg-gray-100 text-gray-700 px-3 py-1 rounded-full hover:bg-gray-200"
                >
                  #{tag.trim()}
                </Link>
              ))}
            </div>
          </div>
        )}
        
        {relatedPosts && relatedPosts.length > 0 && (
          <div className="mt-12 pt-8 border-t">
            <h3 className="text-2xl font-bold mb-6">Related Articles</h3>
            <div className="grid md:grid-cols-3 gap-6">
              {relatedPosts.map((related: any) => (
                <Link href={`/blog/${related.slug}`} key={related.id}>
                  <div className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition">
                    {related.featured_image && (
                      <img 
                        src={related.featured_image} 
                        alt={related.title}
                        className="w-full h-32 object-cover"
                      />
                    )}
                    <div className="p-4">
                      <h4 className="font-semibold text-gray-900 line-clamp-2">
                        {related.title}
                      </h4>
                      <p className="text-sm text-gray-500 mt-2">
                        {related.read_time || 5} min read
                      </p>
                    </div>
                  </div>
                </Link>
              ))}
            </div>
          </div>
        )}
      </article>
    </>
  );
}