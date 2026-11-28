import React, { useState } from 'react';
import { Play, Square, Cpu, Radio, ShieldAlert, Sliders, CheckCircle } from 'lucide-react';
import { SimulatorStats } from '../types/telemetry';

interface SimulatorControlProps {
  simulator: SimulatorStats;
  token: string | null;
  onRefresh?: () => void;
}

export const SimulatorControl: React.FC<SimulatorControlProps> = ({
  simulator,
  token,
  onRefresh
}) => {
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState<'SIMULATOR' | 'HARDWARE'>('SIMULATOR');

  const [hardwareForm, setHardwareForm] = useState({
    mountpoint: 'CAMPUS_BASE',
    password: 'basepass123',
    sourceType: 'SERIAL',
    serialPort: 'COM3',
    baudRate: 115200,
    tcpHost: '192.168.1.100',
    tcpPort: 5017
  });

  const toggleSimulator = async () => {
    if (!token) return;
    setLoading(true);
    const endpoint = simulator.is_running ? '/api/v1/simulator/stop' : '/api/v1/simulator/start';
    try {
      await fetch(endpoint, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });
      if (onRefresh) onRefresh();
    } catch (e) {
      console.error('Failed to toggle simulation:', e);
    } finally {
      setLoading(false);
    }
  };

  const handleStartHardwareServer = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!token) return;
    setLoading(true);
    try {
      await fetch('/api/v1/control/server/start', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          mountpoint: hardwareForm.mountpoint,
          password: hardwareForm.password,
          source_type: hardwareForm.sourceType,
          serial_port: hardwareForm.sourceType === 'SERIAL' ? hardwareForm.serialPort : null,
          serial_baud: hardwareForm.baudRate,
          tcp_source_host: hardwareForm.sourceType === 'TCP' ? hardwareForm.tcpHost : null,
          tcp_source_port: hardwareForm.sourceType === 'TCP' ? hardwareForm.tcpPort : null
        })
      });
      alert('Physical Hardware NTRIP Server initiated.');
      if (onRefresh) onRefresh();
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-sm flex flex-col">
      <div className="px-4 py-3 border-b border-slate-800 flex items-center justify-between bg-slate-900/80">
        <div className="flex items-center space-x-2">
          <Sliders className="w-5 h-5 text-amber-400" />
          <h2 className="font-semibold text-sm text-slate-100">Correction Source Controller</h2>
        </div>
        <div className="flex bg-slate-950 p-0.5 rounded-lg border border-slate-800 text-xs">
          <button
            onClick={() => setActiveTab('SIMULATOR')}
            className={`px-3 py-1 rounded-md transition font-medium ${
              activeTab === 'SIMULATOR'
                ? 'bg-amber-500/20 text-amber-300 font-semibold'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            Academic Simulator
          </button>
          <button
            onClick={() => setActiveTab('HARDWARE')}
            className={`px-3 py-1 rounded-md transition font-medium ${
              activeTab === 'HARDWARE'
                ? 'bg-sky-500/20 text-sky-300 font-semibold'
                : 'text-slate-400 hover:text-slate-200'
            }`}
          >
            Physical GNSS Receiver
          </button>
        </div>
      </div>

      <div className="p-4">
        {activeTab === 'SIMULATOR' ? (
          <div className="space-y-4">
            <div className="flex items-center justify-between p-3 rounded-lg bg-slate-950 border border-slate-800">
              <div className="space-y-1">
                <div className="flex items-center gap-2">
                  <span className={`w-2.5 h-2.5 rounded-full ${simulator.is_running ? 'bg-amber-500 animate-ping' : 'bg-slate-600'}`} />
                  <span className="font-mono text-sm font-bold text-slate-100">
                    Status: {simulator.is_running ? 'SIMULATION RUNNING' : 'STANDBY'}
                  </span>
                </div>
                <p className="text-xs text-slate-400">
                  Generates 1 Hz RTCM3 frames (1005 ARP, 1074 GPS, 1084 GLO, 1094 GAL, 1124 BDS) & simulates moving rover.
                </p>
              </div>

              {token ? (
                <button
                  onClick={toggleSimulator}
                  disabled={loading}
                  className={`px-4 py-2 rounded-lg text-xs font-bold font-mono flex items-center gap-2 transition shadow-lg ${
                    simulator.is_running
                      ? 'bg-rose-600 hover:bg-rose-500 text-white'
                      : 'bg-amber-600 hover:bg-amber-500 text-white'
                  }`}
                >
                  {simulator.is_running ? (
                    <>
                      <Square className="w-4 h-4 fill-white" />
                      STOP SIMULATOR
                    </>
                  ) : (
                    <>
                      <Play className="w-4 h-4 fill-white" />
                      START SIMULATOR
                    </>
                  )}
                </button>
              ) : (
                <span className="text-xs text-slate-500 font-mono">Login required to control</span>
              )}
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs font-mono">
              <div className="bg-slate-950 p-2.5 rounded-lg border border-slate-800">
                <div className="text-slate-400">Mountpoint:</div>
                <div className="font-bold text-slate-100">/{simulator.mountpoint}</div>
              </div>
              <div className="bg-slate-950 p-2.5 rounded-lg border border-slate-800">
                <div className="text-slate-400">NTRIP Server:</div>
                <div className={`font-bold ${simulator.server_status === 'CONNECTED' ? 'text-emerald-400' : 'text-slate-400'}`}>
                  {simulator.server_status}
                </div>
              </div>
              <div className="bg-slate-950 p-2.5 rounded-lg border border-slate-800">
                <div className="text-slate-400">NTRIP Client:</div>
                <div className={`font-bold ${simulator.client_status === 'CONNECTED' ? 'text-emerald-400' : 'text-slate-400'}`}>
                  {simulator.client_status}
                </div>
              </div>
              <div className="bg-slate-950 p-2.5 rounded-lg border border-slate-800">
                <div className="text-slate-400">Constellations:</div>
                <div className="font-bold text-sky-400">GPS+GLO+GAL+BDS</div>
              </div>
            </div>
          </div>
        ) : (
          <form onSubmit={handleStartHardwareServer} className="space-y-4 text-xs">
            <div className="bg-sky-950/20 border border-sky-800/40 rounded-lg p-3 text-slate-300">
              <div className="flex items-center gap-2 font-semibold text-sky-300 mb-1">
                <Cpu className="w-4 h-4" />
                Physical GNSS Receiver Hardware Ingestion
              </div>
              <p className="text-[11px] text-slate-400">
                Connect your real RTK Base Station (e.g. u-blox ZED-F9P, Septentrio, Trimble) via USB/Serial or Ethernet TCP.
              </p>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
              <div>
                <label className="block text-slate-400 mb-1 font-mono">Target Mountpoint</label>
                <input
                  type="text"
                  value={hardwareForm.mountpoint}
                  onChange={(e) => setHardwareForm({ ...hardwareForm, mountpoint: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 font-mono"
                />
              </div>

              <div>
                <label className="block text-slate-400 mb-1 font-mono">Connection Interface</label>
                <select
                  value={hardwareForm.sourceType}
                  onChange={(e) => setHardwareForm({ ...hardwareForm, sourceType: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 font-mono"
                >
                  <option value="SERIAL">Serial COM Port (RS232/USB)</option>
                  <option value="TCP">TCP Socket (Ethernet/Wi-Fi)</option>
                </select>
              </div>

              {hardwareForm.sourceType === 'SERIAL' ? (
                <div>
                  <label className="block text-slate-400 mb-1 font-mono">COM Port (e.g. COM3, COM4)</label>
                  <input
                    type="text"
                    value={hardwareForm.serialPort}
                    onChange={(e) => setHardwareForm({ ...hardwareForm, serialPort: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 font-mono"
                  />
                </div>
              ) : (
                <div>
                  <label className="block text-slate-400 mb-1 font-mono">TCP Host IP</label>
                  <input
                    type="text"
                    value={hardwareForm.tcpHost}
                    onChange={(e) => setHardwareForm({ ...hardwareForm, tcpHost: e.target.value })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 font-mono"
                  />
                </div>
              )}
            </div>

            <div className="flex justify-end pt-2">
              <button
                type="submit"
                disabled={loading || !token}
                className="px-4 py-2 text-xs font-semibold text-white bg-sky-600 hover:bg-sky-500 rounded-lg transition"
              >
                Connect Physical Receiver
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
};
