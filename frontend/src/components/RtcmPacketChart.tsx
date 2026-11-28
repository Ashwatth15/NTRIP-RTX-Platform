import React from 'react';
import { BarChart3, Database } from 'lucide-react';

interface RtcmPacketChartProps {
  packetDistribution?: Record<string, number>;
  totalPackets: number;
}

const RTCM_METADATA: Record<string, { name: string; gnss: string; color: string }> = {
  '1005': { name: 'Stationary RTK ARP', gnss: 'Antenna Ref', color: 'bg-sky-500' },
  '1006': { name: 'Stationary ARP + Height', gnss: 'Antenna Ref', color: 'bg-sky-400' },
  '1074': { name: 'GPS MSM4 Full Obs', gnss: 'GPS (USA)', color: 'bg-indigo-500' },
  '1084': { name: 'GLONASS MSM4 Full Obs', gnss: 'GLO (RUS)', color: 'bg-rose-500' },
  '1094': { name: 'Galileo MSM4 Full Obs', gnss: 'GAL (EU)', color: 'bg-amber-500' },
  '1124': { name: 'BeiDou MSM4 Full Obs', gnss: 'BDS (CHN)', color: 'bg-emerald-500' },
};

export const RtcmPacketChart: React.FC<RtcmPacketChartProps> = ({
  packetDistribution = {},
  totalPackets = 0
}) => {
  const entries = Object.entries(packetDistribution);
  const maxCount = Math.max(...Object.values(packetDistribution), 1);

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-4 flex flex-col justify-between shadow-sm">
      <div className="flex items-center justify-between pb-3 border-b border-slate-800 mb-4">
        <div className="flex items-center space-x-2">
          <BarChart3 className="w-5 h-5 text-indigo-400" />
          <h2 className="font-semibold text-sm text-slate-100">RTCM 3.x Message Distribution</h2>
        </div>
        <div className="flex items-center space-x-1.5 text-xs text-slate-400 font-mono">
          <Database className="w-3.5 h-3.5 text-slate-500" />
          <span>Total Decoded: {totalPackets.toLocaleString()}</span>
        </div>
      </div>

      {entries.length === 0 ? (
        <div className="py-8 text-center text-slate-500 text-xs font-mono">
          Waiting for incoming RTCM 3 binary stream frames...
        </div>
      ) : (
        <div className="space-y-3">
          {entries.map(([msgId, count]) => {
            const meta = RTCM_METADATA[msgId] || {
              name: `Type ${msgId} Message`,
              gnss: 'Generic RTCM',
              color: 'bg-slate-500'
            };
            const percentage = Math.round((count / (totalPackets || 1)) * 100);
            const barWidth = Math.min(Math.round((count / maxCount) * 100), 100);

            return (
              <div key={msgId} className="space-y-1">
                <div className="flex items-center justify-between text-xs">
                  <div className="flex items-center space-x-2">
                    <span className="font-mono font-bold text-slate-200">Msg {msgId}</span>
                    <span className="text-slate-400 hidden sm:inline">{meta.name}</span>
                    <span className="px-1.5 py-0.2 rounded text-[10px] bg-slate-800 text-slate-300 font-medium">
                      {meta.gnss}
                    </span>
                  </div>
                  <div className="flex items-center space-x-2 font-mono">
                    <span className="text-slate-200 font-semibold">{count.toLocaleString()} pkts</span>
                    <span className="text-slate-500 text-[11px]">({percentage}%)</span>
                  </div>
                </div>
                <div className="w-full h-2 bg-slate-800 rounded-full overflow-hidden">
                  <div
                    className={`h-full ${meta.color} transition-all duration-500 rounded-full`}
                    style={{ width: `${barWidth}%` }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
