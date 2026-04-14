import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const postApi = {
  getAll: (params?: any) => api.get('/posts/', { params }),
  getBySlug: (slug: string) => api.get(`/posts/${slug}/`),
  getFeatured: () => api.get('/posts/featured/'),
  getComments: (slug: string) => api.get(`/posts/${slug}/comments/`),
};

export const categoryApi = {
  getAll: () => api.get('/categories/'),
  getBySlug: (slug: string) => api.get(`/categories/${slug}/`),
};

export default api;
