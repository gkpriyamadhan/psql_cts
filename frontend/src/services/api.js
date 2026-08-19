import axios from 'axios';

// Backend API base URL
const API_BASE_URL = 'http://127.0.0.1:8001';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor to include JWT token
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

// Add response interceptor to handle errors globally
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token is invalid or expired
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Authentication API
export const authAPI = {
  /**
   * Sign up a new user
   * @param {Object} userData - {name, email, password, role}
   * @returns {Promise} User data
   */
  signup: async (userData) => {
    try {
      const response = await api.post('/auth/signup', userData);
      return { success: true, data: response.data };
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || 'Signup failed. Please try again.',
      };
    }
  },

  /**
   * Login user and get JWT token
   * @param {Object} credentials - {email, password}
   * @returns {Promise} Login response with token
   */
  login: async (credentials) => {
    try {
      const response = await api.post('/auth/login', credentials);
      const { access_token, user_id, name, email, role } = response.data;
      
      // Store token and user info
      localStorage.setItem('access_token', access_token);
      localStorage.setItem('user', JSON.stringify({ user_id, name, email, role }));
      
      return { success: true, data: response.data };
    } catch (error) {
      // Extract error message from backend
      let errorMessage = 'Login failed. Please try again.';
      
      if (error.response?.data?.detail) {
        const detail = error.response.data.detail;
        
        // Check for specific error messages
        if (detail.toLowerCase().includes('incorrect email') || 
            detail.toLowerCase().includes('incorrect password') ||
            detail.toLowerCase().includes('incorrect email or password')) {
          errorMessage = 'Wrong email or password. Please check your credentials.';
        } else {
          errorMessage = detail;
        }
      } else if (error.message === 'Network Error') {
        errorMessage = 'Cannot connect to server. Please check if the backend is running.';
      }
      
      return {
        success: false,
        error: errorMessage,
      };
    }
  },

  /**
   * Get current authenticated user
   * @returns {Promise} User data
   */
  getMe: async () => {
    try {
      const response = await api.get('/auth/me');
      return { success: true, data: response.data };
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || 'Failed to get user data.',
      };
    }
  },

  /**
   * Logout user
   */
  logout: () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
  },

  /**
   * Check if user is authenticated
   * @returns {boolean}
   */
  isAuthenticated: () => {
    return !!localStorage.getItem('access_token');
  },

  /**
   * Get stored user data
   * @returns {Object|null}
   */
  getStoredUser: () => {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  },
};

export default api;
