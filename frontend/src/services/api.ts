import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000/api';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor to include auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Add response interceptor to handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  login: (email: string, password: string) =>
    api.post('/auth/login', { username: email, password }),
  
  register: (userData: any) =>
    api.post('/auth/register', userData),
  
  testToken: () =>
    api.get('/auth/test-token'),
};

// Users API
export const usersAPI = {
  getMe: () =>
    api.get('/users/me'),
  
  updateMe: (userData: any) =>
    api.put('/users/me', userData),
};

// Restaurants API
export const restaurantsAPI = {
  getAll: (params?: any) =>
    api.get('/restaurants', { params }),
  
  create: (restaurantData: any) =>
    api.post('/restaurants', restaurantData),
  
  getMyRestaurant: () =>
    api.get('/restaurants/me'),
  
  updateMyRestaurant: (restaurantData: any) =>
    api.put('/restaurants/me', restaurantData),
};

// Volunteers API
export const volunteersAPI = {
  getAll: (params?: any) =>
    api.get('/volunteers', { params }),
  
  create: (volunteerData: any) =>
    api.post('/volunteers', volunteerData),
  
  getMyVolunteer: () =>
    api.get('/volunteers/me'),
  
  updateMyVolunteer: (volunteerData: any) =>
    api.put('/volunteers/me', volunteerData),
  
  getAvailable: () =>
    api.get('/volunteers/available'),
};

// Shelters API
export const sheltersAPI = {
  getAll: (params?: any) =>
    api.get('/shelters', { params }),
  
  create: (shelterData: any) =>
    api.post('/shelters', shelterData),
  
  getMyShelter: () =>
    api.get('/shelters/me'),
  
  updateMyShelter: (shelterData: any) =>
    api.put('/shelters/me', shelterData),
};

// Deliveries API
export const deliveriesAPI = {
  getAll: (params?: any) =>
    api.get('/deliveries', { params }),
  
  create: (deliveryData: any) =>
    api.post('/deliveries', deliveryData),
  
  getById: (id: number) =>
    api.get(`/deliveries/${id}`),
  
  assign: (id: number) =>
    api.put(`/deliveries/${id}/assign`),
  
  updateStatus: (id: number, status: string) =>
    api.put(`/deliveries/${id}/status`, { status }),
};

export default api;
