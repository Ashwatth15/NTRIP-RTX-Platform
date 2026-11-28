import { useState, useEffect } from 'react';

interface User {
  id: number;
  username: string;
  role: string;
}

export function useAuth() {
  const [token, setToken] = useState<string | null>(() => localStorage.getItem('ntrip_token'));
  const [user, setUser] = useState<User | null>(() => {
    const saved = localStorage.getItem('ntrip_user');
    return saved ? JSON.parse(saved) : null;
  });
  const [loading, setLoading] = useState(false);

  const login = async (username: string, password: string): Promise<boolean> => {
    setLoading(true);
    try {
      const res = await fetch('/api/v1/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password })
      });
      if (!res.ok) {
        throw new Error('Invalid credentials');
      }
      const data = await res.json();
      localStorage.setItem('ntrip_token', data.access_token);
      localStorage.setItem('ntrip_user', JSON.stringify(data.user));
      setToken(data.access_token);
      setUser(data.user);
      return true;
    } catch (e) {
      return false;
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem('ntrip_token');
    localStorage.removeItem('ntrip_user');
    setToken(null);
    setUser(null);
  };

  return { token, user, isAuthenticated: !!token, login, logout, loading };
}
