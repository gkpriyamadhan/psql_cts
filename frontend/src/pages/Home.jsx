import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Home = () => {
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  if (!user) {
    return (
      <div className="loading-container">
        <div className="spinner"></div>
        <p>Loading user data...</p>
      </div>
    );
  }

  return (
    <div className="home-container">
      <nav className="navbar">
        <div className="navbar-content">
          <h1 className="navbar-title">VBC Command Center</h1>
          <button onClick={handleLogout} className="btn-logout">
            Logout
          </button>
        </div>
      </nav>

      <main className="main-content">
        <div className="welcome-card">
          <div className="welcome-header">
            <h2>Welcome, {user.name}</h2>
            <p className="welcome-subtitle">Healthcare Analytics Dashboard</p>
          </div>

          <div className="user-info">
            <div className="info-item">
              <span className="info-label">Role:</span>
              <span className="info-value role-badge">{user.role}</span>
            </div>
            <div className="info-item">
              <span className="info-label">Email:</span>
              <span className="info-value">{user.email}</span>
            </div>
            <div className="info-item">
              <span className="info-label">User ID:</span>
              <span className="info-value">{user.id}</span>
            </div>
            {user.created_at && (
              <div className="info-item">
                <span className="info-label">Member Since:</span>
                <span className="info-value">
                  {new Date(user.created_at).toLocaleDateString('en-US', {
                    year: 'numeric',
                    month: 'long',
                    day: 'numeric'
                  })}
                </span>
              </div>
            )}
          </div>

          <div className="dashboard-placeholder">
            <div className="placeholder-icon">📊</div>
            <h3>Dashboard Coming Soon</h3>
            <p>
              This is a demo authentication integration. The VBC analytics dashboard
              will be built in the next phase.
            </p>
          </div>
        </div>
      </main>
    </div>
  );
};

export default Home;
