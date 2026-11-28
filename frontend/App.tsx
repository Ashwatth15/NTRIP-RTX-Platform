import React from 'react';
import { useAuth } from './hooks/useAuth';
import { useWebSocket } from './hooks/useWebSocket';
import { Navbar } from './components/Navbar';
import { Dashboard } from './pages/Dashboard';
import { LoginPage } from './pages/LoginPage';

export function App() {
  const { token, user, isAuthenticated, login, logout, loading } = useAuth();
  const { telemetry, isConnected } = useWebSocket();

  if (!isAuthenticated) {
    return <LoginPage onLogin={login} loading={loading} />;
  }

  const isSimulating = telemetry?.simulator?.is_running ?? false;

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col font-sans selection:bg-sky-500 selection:text-white">
      <Navbar
        isConnected={isConnected}
        isSimulating={isSimulating}
        username={user?.username}
        onLogout={logout}
      />
      <main className="flex-1">
        <Dashboard
          telemetry={telemetry}
          token={token}
        />
      </main>
      <footer className="border-t border-slate-900 bg-slate-950/80 px-4 py-4 text-center text-xs text-slate-500 font-mono">
        Major Project: Development of NTRIP Caster, Client and Server for RTK Correction Transmission and Reception
      </footer>
    </div>
  );
}

export default App;
