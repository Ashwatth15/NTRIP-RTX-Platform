import React from 'react';
import { Activity, Wifi, Radio, Server, Layers, Gauge } from 'lucide-react';
import { TelemetryPayload } from '../types/telemetry';
import { StatCard } from '../components/StatCard';
import { MapView } from '../components/MapView';
import { RtcmPacketChart } from '../components/RtcmPacketChart';
import { MountpointTable } from '../components/MountpointTable';
import { LiveLogViewer } from '../components/LiveLogViewer';
import { SimulatorControl } from '../components/SimulatorControl';

interface DashboardProps {
  telemetry: TelemetryPayload | null;
  token: string | null;
}

export const Dashboard: React.FC<DashboardProps> = ({ telemetry, token }) => {
  const caster = telemetry?.caster;
  const mountpoints = telemetry?.mountpoints || [];
  const rovers = telemetry?.rovers || [];
  const simulator = telemetry?.simulator || {
    is_running: false,
    mountpoint: 'CAMPUS_BASE',
    server_status: 'STOPPED',
    client_status: 'STOPPED'
  };

  const formatUptime = (seconds?: number) => {
    if (!seconds) return '0s';
    const hrs = Math.floor(seconds / 3600);
    const mins = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;
    if (hrs > 0) return `${hrs}h ${mins}m ${secs}s`;
    if (mins > 0) return `${mins}m ${secs}s`;
    return `${secs}s`;
  };

  const formatBitrate = (bps?: number) => {
    if (!bps || bps <= 0) return '0 bps';
    if (bps >= 1000000) return `${(bps / 1000000).toFixed(2)} Mbps`;
    if (bps >= 1000) return `${(bps / 1000).toFixed(1)} kbps`;
    return `${Math.round(bps)} bps`;
  };

  // Aggregate packet breakdown
  const packetDistribution: Record<string, number> = {};
  let totalPackets = 0;
  mountpoints.forEach((mp) => {
    totalPackets += mp.total_packets;
    if (mp.packet_distribution) {
      Object.entries(mp.packet_distribution).forEach(([k, v]) => {
        packetDistribution[k] = (packetDistribution[k] || 0) + v;
      });
    }
  });

  return (
    <div className="p-4 lg:p-8 space-y-6 max-w-7xl mx-auto">
      {/* KPI Top Row */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          title="NTRIP Caster Status"
          value={caster?.status || 'OFFLINE'}
          subtitle={`TCP Port ${caster?.port || 2101} • Up ${formatUptime(caster?.uptime_seconds)}`}
          icon={<Radio className="w-5 h-5" />}
          trendColor={caster?.status === 'ONLINE' ? 'emerald' : 'rose'}
          badge={caster?.status === 'ONLINE' ? 'READY' : 'OFFLINE'}
        />

        <StatCard
          title="Throughput Bitrate"
          value={formatBitrate(caster?.current_bitrate_bps)}
          subtitle={`${((caster?.total_bytes_in || 0) / 1024).toFixed(1)} KB cumulative`}
          icon={<Gauge className="w-5 h-5" />}
          trendColor="sky"
        />

        <StatCard
          title="Connected Rovers"
          value={rovers.length}
          subtitle={`${caster?.active_sources || 0} active Base source`}
          icon={<Wifi className="w-5 h-5" />}
          trendColor="indigo"
          badge={`${rovers.filter(r => r.fix_quality === 4).length} RTK Fix`}
        />

        <StatCard
          title="Decoded RTCM Frames"
          value={totalPackets.toLocaleString()}
          subtitle="MSM4 & Msg 1005 ARP Frames"
          icon={<Activity className="w-5 h-5" />}
          trendColor="amber"
        />
      </div>

      {/* Simulator vs Hardware Controller */}
      <SimulatorControl
        simulator={simulator}
        token={token}
      />

      {/* Map & RTCM Distribution Row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <MapView
            mountpoints={mountpoints}
            rovers={rovers}
          />
        </div>
        <div className="lg:col-span-1">
          <RtcmPacketChart
            packetDistribution={packetDistribution}
            totalPackets={totalPackets}
          />
        </div>
      </div>

      {/* Mountpoints Table */}
      <MountpointTable
        mountpoints={mountpoints}
        token={token}
      />

      {/* Live Event Logs */}
      <LiveLogViewer
        initialLogs={telemetry?.recent_logs}
      />
    </div>
  );
};
