import React from 'react';

interface StatCardProps {
  title: string;
  value: string | number;
  subtitle?: string;
  icon: React.ReactNode;
  badge?: string;
  trendColor?: 'emerald' | 'sky' | 'amber' | 'indigo' | 'rose';
}

export const StatCard: React.FC<StatCardProps> = ({
  title,
  value,
  subtitle,
  icon,
  badge,
  trendColor = 'sky'
}) => {
  const colorMap = {
    emerald: 'text-emerald-400 bg-emerald-500/10 border-emerald-500/20',
    sky: 'text-sky-400 bg-sky-500/10 border-sky-500/20',
    amber: 'text-amber-400 bg-amber-500/10 border-amber-500/20',
    indigo: 'text-indigo-400 bg-indigo-500/10 border-indigo-500/20',
    rose: 'text-rose-400 bg-rose-500/10 border-rose-500/20'
  };

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-4 flex flex-col justify-between shadow-sm hover:border-slate-700 transition">
      <div className="flex items-center justify-between mb-3">
        <span className="text-xs font-medium text-slate-400">{title}</span>
        <div className={`p-2 rounded-lg border ${colorMap[trendColor]}`}>
          {icon}
        </div>
      </div>
      <div>
        <div className="text-2xl font-bold font-mono text-slate-100">{value}</div>
        {(subtitle || badge) && (
          <div className="flex items-center justify-between mt-1 text-xs">
            {subtitle && <span className="text-slate-400 truncate">{subtitle}</span>}
            {badge && (
              <span className={`px-2 py-0.5 rounded font-mono ${colorMap[trendColor]}`}>
                {badge}
              </span>
            )}
          </div>
        )}
      </div>
    </div>
  );
};
