'use client';

import { useQuery } from '@tanstack/react-query';
import { postService } from '@/services/api';
import Link from 'next/link';
import SEO from '@/components/SEO';

export default function Home() {
  const { data: postsData, isLoading, error } = useQuery({
    queryKey: ['posts'],
    queryFn: () => postService.getAll().then(res => res.data),
  });

  // Ensure posts is an array
  const posts = Array.isArray(postsData) ? postsData : postsData?.results || [];

  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading amazing content...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="text-center text-red-500">
          <p className="text-xl">Unable to connect to the server</p>
          <p className="text-sm mt-2">Make sure the Django backend is running on port 8000</p>
          <button 
            onClick={() => window.location.reload()} 
            className="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <>
      <SEO
        title="Home"
        description="Afrovexa - Bridging social entertainment with technical and business opportunities in Africa. Latest news, tech insights, entertainment, and sports from East Africa and beyond."
        canonicalUrl="/"
        tags={['African news', 'technology', 'entertainment', 'sports', 'business', 'Tanzania', 'Kenya', 'Uganda']}
      />
    
      {/* Hero Section */}
      <div className="relative bg-gradient-to-r from-blue-600 to-purple-600 text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24">
          <h1 className="text-4xl md:text-6xl font-bold mb-4">Welcome to Afrovexa</h1>
          <p className="text-xl md:text-2xl mb-8">Bridging entertainment with technical and business opportunities</p>
          <button 
            onClick={() => window.scrollTo({ top: window.innerHeight, behavior: 'smooth' })}
            className="bg-white text-blue-600 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition"
          >
            Explore Now
          </button>
        </div>
      </div>

      {/* Posts Grid */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <h2 className="text-3xl font-bold mb-8">Latest Posts</h2>
        {posts.length === 0 && (
          <div className="text-center py-12 bg-gray-50 rounded-lg">
            <p className="text-gray-500">No posts yet.</p>
            <p className="text-sm text-gray-400 mt-2">Login to admin panel to add your first post</p>
          </div>
        )}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {posts.map((post: any) => (
            <Link href={`/post/${post.slug}`} key={post.id}>
              <div className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow cursor-pointer h-full flex flex-col">
                {/* ✅ FIXED: Use display_image instead of image_url */}
                {post.display_image && (
                  <img 
                    src={post.display_image} 
                    alt={post.title} 
                    className="w-full h-48 object-cover"
                    onError={(e) => {
                      (e.target as HTMLImageElement).style.display = 'none';
                    }}
                  />
                )}
                <div className="p-6 flex-1 flex flex-col">
                  <span className="text-sm text-blue-600 font-semibold">
                    {post.category_name || 'Uncategorized'}
                  </span>
                  <h3 className="text-xl font-bold mt-2 mb-3 line-clamp-2">{post.title}</h3>
                  <p className="text-gray-600 line-clamp-3 flex-1">
                    {post.excerpt || (post.content ? post.content.substring(0, 150) : 'No content available')}...
                  </p>
                  <div className="mt-4 text-sm text-gray-500">
                    By {post.author_name || 'Unknown'} • {post.created_at ? new Date(post.created_at).toLocaleDateString() : 'Recent'}
                  </div>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </>
  );
}