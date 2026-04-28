"use client";

import { useQuery } from '@tanstack/react-query';
import { postApi } from '@/lib/api';
import { useParams } from 'next/navigation';
import Link from 'next/link';
import SEO from '@/components/SEO';

export default function PostPage() {
  const params = useParams();
  const slug = params.slug as string;
  
  const { data: post, isLoading, error } = useQuery({
    queryKey: ['post', slug],
    queryFn: () => postApi.getBySlug(slug).then(res => res.data),
  });
  
  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-96">
        <div className="text-gray-500">Loading post...</div>
      </div>
    );
  }
  
  if (error || !post) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-12 text-center">
        <h1 className="text-2xl font-bold text-red-600">Error loading post</h1>
        <Link href="/" className="text-blue-600 hover:underline mt-4 inline-block">
          ← Back to home
        </Link>
      </div>
    );
  }
  
  // Get the image URL from the correct field
  const imageUrl = post.display_image || post.image_url;
  
  return (
    <>
      <SEO
        title={post.title}
        description={post.excerpt || post.content?.substring(0, 160)}
        canonicalUrl={`/post/${post.slug}`}
        image={imageUrl}
        publishedTime={post.created_at}
        updatedTime={post.updated_at}
        author={post.author_name}
        tags={post.tags?.split(',')}
        type="article"
        breadcrumbs={[
          { name: 'Home', path: '/' },
          { name: post.category_name, path: `/category/${post.category_slug || post.category}` },
          { name: post.title, path: `/post/${post.slug}` },
        ]}
      />
      
      <article className="max-w-4xl mx-auto px-4 py-12">
        <Link href="/" className="text-blue-600 hover:underline mb-6 inline-block">
          ← Back to home
        </Link>
        
        <header className="mb-8">
          <div className="flex items-center gap-2 mb-4">
            <Link href={`/category/${post.category_slug || post.category}`}>
              <span className="text-sm text-blue-600 bg-blue-50 px-3 py-1 rounded-full hover:bg-blue-100 cursor-pointer">
                {post.category_name}
              </span>
            </Link>
            <span className="text-sm text-gray-500">
              {new Date(post.created_at).toLocaleDateString()}
            </span>
          </div>
          <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
            {post.title}
          </h1>
          <div className="flex items-center justify-between text-gray-600">
            <span>By {post.author_name}</span>
            <span>👁️ {post.views_count} views</span>
          </div>
        </header>
        
        {/* Updated image display - uses display_image field */}
        {imageUrl && (
          <div className="mb-8 rounded-lg overflow-hidden">
            <img 
              src={imageUrl} 
              alt={post.title}
              className="w-full h-auto object-cover"
              onError={(e) => {
                console.error('Image failed to load:', imageUrl);
                e.currentTarget.style.display = 'none';
              }}
            />
          </div>
        )}
        
        <div 
          className="prose prose-lg max-w-none"
          dangerouslySetInnerHTML={{ __html: post.content }}
        />
        
        {post.tags && (
          <div className="mt-8 pt-6 border-t">
            <h3 className="text-sm font-semibold text-gray-900 mb-2">Tags:</h3>
            <div className="flex flex-wrap gap-2">
              {post.tags.split(',').map((tag: string) => (
                <span key={tag} className="text-sm bg-gray-100 text-gray-700 px-3 py-1 rounded-full">
                  #{tag.trim()}
                </span>
              ))}
            </div>
          </div>
        )}
      </article>
    </>
  );
}