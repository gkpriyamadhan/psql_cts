import React, { createContext, useState, useContext, useEffect } from 'react';
import { authAPI } from '../services/api';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Check authentication status on mount
  useEffect(() => {
    checkAuth();
  }, []);

  const checkAuth = async () => {
    const storedUser = authAPI.getStoredUser();
    const isAuthenticated = authAPI.isAuthenticated();

    if (isAuthenticated && storedUser) {
      // Verify token with backend
      const result = await authAPI.getMe();
      if (result.success) {
        setUser(result.data);
      } else {
        // Token is invalid
        authAPI.logout();
        setUser(null);
      }
    }
    setLoading(false);
  };

  const login = async (credentials) => {
    setError(null);
    setLoading(true);
    
    const result = await authAPI.login(credentials);
    
    if (result.success) {
      // Fetch full user data
      const meResult = await authAPI.getMe();
      if (meResult.success) {
        setUser(meResult.data);
        setLoading(false);
        return { success: true };
      }
    }
    
    setError(result.error);
    setLoading(false);
    return { success: false, error: result.error };
  };

  const signup = async (userData) => {
    setError(null);
    setLoading(true);
    
    const result = await authAPI.signup(userData);
    setLoading(false);
    
    if (result.success) {
      return { success: true, data: result.data };
    }
    
    setError(result.error);
    return { success: false, error: result.error };
  };

  const logout = () => {
    authAPI.logout();
    setUser(null);
    setError(null);
  };

  const value = {
    user,
    loading,
    error,
    login,
    signup,
    logout,
    isAuthenticated: !!user,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};
