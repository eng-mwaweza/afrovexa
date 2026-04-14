import { NextSeo, ArticleJsonLd, BreadcrumbJsonLd } from 'next-seo';

interface SEOProps {
  title: string;
  description: string;
  canonicalUrl?: string;
  image?: string;
  publishedTime?: string;
  updatedTime?: string;
  author?: string;
  tags?: string[];
  type?: 'article' | 'website';
  breadcrumbs?: Array<{ name: string; path: string }>;
}

export default function SEO({ 
  title, 
  description, 
  canonicalUrl, 
  image, 
  publishedTime, 
  updatedTime,
  author,
  tags,
  type = 'website',
  breadcrumbs
}: SEOProps) {
  const siteUrl = process.env.NEXT_PUBLIC_SITE_URL || 'http://localhost:3000';
  const siteTitle = 'Afrovexa - Tech & Entertainment Hub';
  const fullTitle = `${title} | Afrovexa`;
  
  return (
    <>
      <NextSeo
        title={fullTitle}
        description={description}
        canonical={canonicalUrl ? `${siteUrl}${canonicalUrl}` : siteUrl}
        openGraph={{
          url: canonicalUrl ? `${siteUrl}${canonicalUrl}` : siteUrl,
          title: fullTitle,
          description: description,
          images: image ? [
            {
              url: image,
              alt: title,
              width: 1200,
              height: 630,
            }
          ] : [],
          siteName: 'Afrovexa',
          type: type,
          ...(publishedTime && {
            article: {
              publishedTime: publishedTime,
              modifiedTime: updatedTime || publishedTime,
              authors: author ? [author] : [],
              tags: tags,
            },
          }),
        }}
        twitter={{
          handle: '@afrovexa',
          site: '@afrovexa',
          cardType: 'summary_large_image',
        }}
        additionalMetaTags={[
          { name: 'keywords', content: tags?.join(', ') || 'African news, technology, entertainment, sports, business' },
          { name: 'author', content: author || 'Afrovexa Team' },
          { name: 'viewport', content: 'width=device-width, initial-scale=1.0' },
          { name: 'theme-color', content: '#2563eb' },
        ]}
        additionalLinkTags={[
          { rel: 'icon', href: '/favicon.ico' },
          { rel: 'apple-touch-icon', href: '/apple-touch-icon.png' },
        ]}
      />
      
      {/* Article Structured Data */}
      {type === 'article' && publishedTime && (
        <ArticleJsonLd
          type="Article"
          url={`${siteUrl}${canonicalUrl}`}
          title={fullTitle}
          images={image ? [image] : []}
          datePublished={publishedTime}
          dateModified={updatedTime || publishedTime}
          authorName={author || 'Afrovexa Team'}
          publisherName="Afrovexa"
          publisherLogo={`${siteUrl}/logo.png`}
          description={description}
        />
      )}
      
      {/* Breadcrumb Structured Data */}
      {breadcrumbs && breadcrumbs.length > 0 && (
        <BreadcrumbJsonLd
          itemListElements={breadcrumbs.map((crumb, index) => ({
            position: index + 1,
            name: crumb.name,
            item: `${siteUrl}${crumb.path}`,
          }))}
        />
      )}
    </>
  );
}