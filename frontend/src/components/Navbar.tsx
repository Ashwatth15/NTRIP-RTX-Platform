import React from 'react';
import { Radio, Activity, LogOut, BookOpen, Layers } from 'lucide-react';

interface NavbarProps {
  isConnected: boolean;
  isSimulating: boolean;
  username?: string;
  onLogout: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({ isConnected, isSimulating, username, onLogout }) => {
  return (
    <header className="bg-slate-900/90 backdrop-blur border-b border-slate-800 sticky top-0 z-50 px-4 lg:px-8 py-3 flex items-center justify-between">
      <div className="flex items-center space-x-3">
        <div className="bg-sky-500/10 p-2 rounded-lg border border-sky-500/20 text-sky-400">
          <Radio className="w-6 h-6 animate-pulse" />
        </div>
        <div>
          <h1 className="font-bold text-lg text-slate-100 flex items-center gap-2">
            NTRIP RTK Platform
            <span className="text-xs px-2 py-0.5 rounded-full font-mono font-normal bg-sky-950 text-sky-400 border border-sky-800">
              v1.0 Academic
            </span>
          </h1>
          <p className="text-xs text-slate-400 hidden sm:block">
            Caster, Server & Client for RTK Correction Transmission & Reception
          </p>
        </div>
      </div>

      <div className="flex items-center space-x-3">
        {/* WebSocket Connection status */}
        <div className="flex items-center space-x-1.5 px-3 py-1 rounded-full text-xs font-mono bg-slate-800/80 border border-slate-700">
          <span className={`w-2 h-2 rounded-full ${isConnected ? 'bg-emerald-500 animate-ping' : 'bg-rose-500'}`} />
          <span className={isConnected ? 'text-emerald-400' : 'text-rose-400'}>
            {isConnected ? 'TELEMETRY LIVE' : 'CONNECTING...'}
          </span>
        </div>

        {/* Simulator mode indicator */}
        <div className={`hidden md:flex items-center space-x-1.5 px-3 py-1 rounded-full text-xs font-medium border ${
          isSimulating 
            ? 'bg-amber-500/10 text-amber-400 border-amber-500/30' 
            : 'bg-indigo-500/10 text-indigo-400 border-indigo-500/30'
        }`}>
          <Layers className="w-3.5 h-3.5" />
          <span>{isSimulating ? 'SIMULATOR ACTIVE' : 'HARDWARE READY'}</span>
        </div>

        {/* API Docs link */}
        <a
          href="/docs"
          target="_blank"
          rel="noopener noreferrer"
          className="flex items-center space-x-1 px-3 py-1 text-xs text-slate-300 hover:text-white bg-slate-800 hover:bg-slate-750 border border-slate-700 rounded-lg transition"
        >
          <BookOpen className="w-3.5 h-3.5" />
          <span className="hidden sm:inline">API Docs</span>
        </a>

        {/* User logout */}
        {username && (
          <div className="flex items-center space-x-2 border-l border-slate-800 pl-3">
            <span className="text-xs text-slate-400 hidden md:inline">
              User: <span className="text-slate-200 font-semibold">{username}</span>
            </span>
            <button
              onClick={onLogout}
              className="p-1.5 text-slate-400 hover:text-rose-400 hover:bg-rose-500/10 rounded-lg transition"
              title="Logout"
            >
              <LogOut className="w-4 h-4" />
            </button>
          </div>
        )}
      </div>
    </header>
  );
};
