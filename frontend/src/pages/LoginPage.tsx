import React, { useState } from 'react';
import { Radio, Lock, User, ArrowRight, ShieldCheck } from 'lucide-react';

interface LoginPageProps {
  onLogin: (u: string, p: string) => Promise<boolean>;
  loading: boolean;
}

export const LoginPage: React.FC<LoginPageProps> = ({ onLogin, loading }) => {
  const [username, setUsername] = useState('admin');
  const [password, setPassword] = useState('admin123');
  const [error, setError] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(false);
    const success = await onLogin(username, password);
    if (!success) {
      setError(true);
    }
  };

  const setPreset = (u: string, p: string) => {
    setUsername(u);
    setPassword(p);
  };

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center p-4">
      <div className="w-full max-w-md bg-slate-900 border border-slate-800 rounded-2xl p-8 shadow-2xl space-y-6">
        <div className="text-center space-y-2">
          <div className="inline-flex p-3 rounded-2xl bg-sky-500/10 border border-sky-500/20 text-sky-400">
            <Radio className="w-8 h-8 animate-pulse" />
          </div>
          <h1 className="text-xl font-bold text-slate-100">
            NTRIP RTK Platform
          </h1>
          <p className="text-xs text-slate-400">
            Major Academic Project: NTRIP Caster, Server & Client
          </p>
        </div>

        {error && (
          <div className="p-3 rounded-lg bg-rose-500/10 border border-rose-500/30 text-rose-400 text-xs text-center font-medium">
            Invalid credentials. Please verify username and password.
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-xs font-medium text-slate-400 mb-1">Username</label>
            <div className="relative">
              <User className="w-4 h-4 text-slate-500 absolute left-3 top-2.5" />
              <input
                type="text"
                required
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                className="w-full bg-slate-950 border border-slate-800 rounded-xl pl-9 pr-3 py-2 text-sm text-slate-100 focus:outline-none focus:border-sky-500 font-mono transition"
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-400 mb-1">Password</label>
            <div className="relative">
              <Lock className="w-4 h-4 text-slate-500 absolute left-3 top-2.5" />
              <input
                type="password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full bg-slate-950 border border-slate-800 rounded-xl pl-9 pr-3 py-2 text-sm text-slate-100 focus:outline-none focus:border-sky-500 font-mono transition"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-2.5 px-4 bg-sky-600 hover:bg-sky-500 text-white font-semibold text-sm rounded-xl flex items-center justify-center gap-2 shadow-lg shadow-sky-600/20 transition duration-150 disabled:opacity-50"
          >
            {loading ? 'Authenticating...' : (
              <>
                Sign In to Dashboard
                <ArrowRight className="w-4 h-4" />
              </>
            )}
          </button>
        </form>

        <div className="pt-4 border-t border-slate-800 text-xs">
          <div className="text-slate-400 mb-2 flex items-center gap-1">
            <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
            Quick Demo Credentials:
          </div>
          <button
            type="button"
            onClick={() => setPreset('admin', 'admin123')}
            className="w-full py-1.5 px-2 bg-slate-950 hover:bg-slate-800/80 border border-slate-800 rounded-lg text-slate-300 font-mono text-[11px] text-left transition flex justify-between items-center"
          >
            <span>admin / admin123</span>
            <span className="text-sky-400 font-sans text-[10px]">Autofill</span>
          </button>
        </div>
      </div>
    </div>
  );
};
