import axios from 'axios';

// HARDCODED FOR PRODUCTION TESTING
const API_BASE_URL = 'https://afrovexa-backend.vercel.app/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const postService = {
  getAll: () => api.get('/posts/'),
  getBySlug: (slug: string) => api.get(`/posts/${slug}/`),
  create: (data: any) => api.post('/posts/', data),
};

export const authService = {
  login: (username: string, password: string) => 
    api.post('/token/', { username, password }),
  refresh: (refresh: string) => 
    api.post('/token/refresh/', { refresh }),
};

export default api;