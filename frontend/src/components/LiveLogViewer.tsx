import React, { useState, useEffect } from 'react';
import { Terminal, Download, Filter, RefreshCw } from 'lucide-react';
import { LogEntry } from '../types/telemetry';

interface LiveLogViewerProps {
  initialLogs?: LogEntry[];
}

export const LiveLogViewer: React.FC<LiveLogViewerProps> = ({ initialLogs = [] }) => {
  const [logs, setLogs] = useState<LogEntry[]>(initialLogs);
  const [componentFilter, setComponentFilter] = useState<string>('ALL');
  const [levelFilter, setLevelFilter] = useState<string>('ALL');
  const [loading, setLoading] = useState(false);

  const fetchLogs = async () => {
    setLoading(true);
    try {
      let url = '/api/v1/logs?limit=150';
      if (componentFilter !== 'ALL') url += `&component=${componentFilter}`;
      if (levelFilter !== 'ALL') url += `&level=${levelFilter}`;
      const res = await fetch(url);
      if (res.ok) {
        const data = await res.json();
        setLogs(data);
      }
    } catch (e) {
      console.error('Failed to fetch logs:', e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLogs();
    const interval = setInterval(fetchLogs, 3000);
    return () => clearInterval(interval);
  }, [componentFilter, levelFilter]);

  const downloadExport = (format: 'csv' | 'json') => {
    window.open(`/api/v1/logs/export?format=${format}`, '_blank');
  };

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-sm flex flex-col h-full">
      <div className="px-4 py-3 border-b border-slate-800 flex flex-wrap items-center justify-between gap-2 bg-slate-900/80">
        <div className="flex items-center space-x-2">
          <Terminal className="w-5 h-5 text-emerald-400" />
          <h2 className="font-semibold text-sm text-slate-100">Time-Tagged Event & Audit Logs</h2>
        </div>

        <div className="flex items-center space-x-2">
          {/* Component Filter */}
          <select
            value={componentFilter}
            onChange={(e) => setComponentFilter(e.target.value)}
            className="bg-slate-950 border border-slate-800 text-slate-300 text-xs rounded-lg px-2 py-1 focus:outline-none focus:border-sky-500 font-mono"
          >
            <option value="ALL">All Components</option>
            <option value="CASTER">CASTER</option>
            <option value="SERVER">SERVER</option>
            <option value="CLIENT">CLIENT</option>
            <option value="AUTH">AUTH</option>
          </select>

          {/* Level Filter */}
          <select
            value={levelFilter}
            onChange={(e) => setLevelFilter(e.target.value)}
            className="bg-slate-950 border border-slate-800 text-slate-300 text-xs rounded-lg px-2 py-1 focus:outline-none focus:border-sky-500 font-mono"
          >
            <option value="ALL">All Levels</option>
            <option value="INFO">INFO</option>
            <option value="WARNING">WARNING</option>
            <option value="ERROR">ERROR</option>
          </select>

          {/* Refresh */}
          <button
            onClick={fetchLogs}
            className="p-1.5 text-slate-400 hover:text-white bg-slate-800 rounded-lg transition"
            title="Refresh logs"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
          </button>

          {/* Export CSV / JSON */}
          <button
            onClick={() => downloadExport('csv')}
            className="px-2.5 py-1 text-xs font-medium text-emerald-300 bg-emerald-950/60 hover:bg-emerald-900/60 border border-emerald-800/80 rounded-lg flex items-center gap-1 transition"
          >
            <Download className="w-3.5 h-3.5" />
            CSV
          </button>
          <button
            onClick={() => downloadExport('json')}
            className="px-2.5 py-1 text-xs font-medium text-sky-300 bg-sky-950/60 hover:bg-sky-900/60 border border-sky-800/80 rounded-lg flex items-center gap-1 transition"
          >
            <Download className="w-3.5 h-3.5" />
            JSON
          </button>
        </div>
      </div>

      {/* Terminal Output */}
      <div className="bg-slate-950 p-4 font-mono text-xs overflow-y-auto max-h-[320px] space-y-1.5 select-text">
        {logs.length === 0 ? (
          <div className="text-slate-600 text-center py-8">No log events recorded yet.</div>
        ) : (
          logs.map((log, idx) => {
            const levelColors = {
              INFO: 'text-sky-400 bg-sky-500/10 border-sky-500/20',
              WARNING: 'text-amber-400 bg-amber-500/10 border-amber-500/20',
              ERROR: 'text-rose-400 bg-rose-500/10 border-rose-500/20'
            };
            const timeStr = log.timestamp ? log.timestamp.substring(11, 19) : '--:--:--';

            return (
              <div key={idx} className="flex items-start space-x-2 text-slate-300 leading-relaxed hover:bg-slate-900/40 px-1 py-0.5 rounded transition">
                <span className="text-slate-500 text-[11px] select-none shrink-0">{timeStr}</span>
                <span className={`px-1.5 py-0.1 rounded text-[10px] font-semibold border shrink-0 ${levelColors[log.level] || 'text-slate-400'}`}>
                  {log.level}
                </span>
                <span className="text-slate-400 font-semibold shrink-0">[{log.component}]</span>
                <span className="text-slate-200 break-all">{log.message}</span>
              </div>
            );
          })
        )}
      </div>
    </div>
  );
};
