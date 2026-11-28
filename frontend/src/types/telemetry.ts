export interface BasePosition {
  lat: number;
  lon: number;
  alt: number;
}

export interface MountpointStatus {
  mount: string;
  status: 'STREAMING' | 'IDLE';
  source_ip: string | null;
  connected_clients: number;
  total_bytes: number;
  total_packets: number;
  last_packet_time: number;
  base_position?: BasePosition;
  packet_distribution?: Record<string, number>;
}

export interface RoverClient {
  client_id: string;
  username: string;
  mountpoint: string;
  ip: string;
  port: number;
  user_agent: string;
  connected_at: number;
  latitude: number | null;
  longitude: number | null;
  altitude: number | null;
  satellites: number | null;
  fix_mode: string;
  fix_quality: number;
}

export interface CasterStats {
  status: 'ONLINE' | 'OFFLINE';
  uptime_seconds: number;
  port: number;
  active_sources: number;
  active_clients: number;
  total_bytes_in: number;
  current_bitrate_bps?: number;
}

export interface SimulatorStats {
  is_running: boolean;
  mountpoint: string;
  server_status: string;
  client_status: string;
}

export interface LogEntry {
  timestamp: string;
  level: 'INFO' | 'WARNING' | 'ERROR';
  component: string;
  mountpoint?: string | null;
  message: string;
  metadata?: Record<string, any>;
}

export interface TelemetryPayload {
  caster: CasterStats;
  mountpoints: MountpointStatus[];
  rovers: RoverClient[];
  simulator: SimulatorStats;
  recent_logs: LogEntry[];
}
