import React, { useState } from 'react';
import { Server, Plus, CheckCircle2, Clock, Trash2, Key } from 'lucide-react';
import { MountpointStatus } from '../types/telemetry';

interface MountpointTableProps {
  mountpoints: MountpointStatus[];
  token: string | null;
  onRefresh?: () => void;
}

export const MountpointTable: React.FC<MountpointTableProps> = ({ mountpoints, token, onRefresh }) => {
  const [showModal, setShowModal] = useState(false);
  const [newMount, setNewMount] = useState({
    identifier: '',
    mount_password: '',
    format_type: 'RTCM 3.3',
    latitude: 28.6139,
    longitude: 77.2090
  });
  const [submitting, setSubmitting] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!token) return;
    setSubmitting(true);
    setErrorMsg(null);
    try {
      const res = await fetch('/api/v1/mountpoints', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(newMount)
      });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.detail || 'Failed to create mountpoint');
      }
      setShowModal(false);
      setNewMount({
        identifier: '',
        mount_password: '',
        format_type: 'RTCM 3.3',
        latitude: 28.6139,
        longitude: 77.2090
      });
      if (onRefresh) onRefresh();
    } catch (e: any) {
      setErrorMsg(e.message);
    } finally {
      setSubmitting(false);
    }
  };

  const formatBytes = (bytes: number) => {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-sm flex flex-col">
      <div className="px-4 py-3 border-b border-slate-800 flex items-center justify-between bg-slate-900/80">
        <div className="flex items-center space-x-2">
          <Server className="w-5 h-5 text-sky-400" />
          <h2 className="font-semibold text-sm text-slate-100">Mountpoints & Sourcetable Registry</h2>
        </div>
        {token && (
          <button
            onClick={() => setShowModal(true)}
            className="px-3 py-1 text-xs font-medium text-white bg-sky-600 hover:bg-sky-500 rounded-lg flex items-center gap-1.5 transition"
          >
            <Plus className="w-3.5 h-3.5" />
            Add Mountpoint
          </button>
        )}
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-left text-xs text-slate-300">
          <thead className="bg-slate-950/60 text-slate-400 font-mono border-b border-slate-800">
            <tr>
              <th className="py-2.5 px-4">Mountpoint</th>
              <th className="py-2.5 px-4">Stream State</th>
              <th className="py-2.5 px-4">Source IP</th>
              <th className="py-2.5 px-4">Subscribers</th>
              <th className="py-2.5 px-4">Total Transferred</th>
              <th className="py-2.5 px-4">Packets In</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/60 font-mono">
            {mountpoints.map((mp) => {
              const isStreaming = mp.status === 'STREAMING';
              return (
                <tr key={mp.mount} className="hover:bg-slate-800/40 transition">
                  <td className="py-2.5 px-4 font-bold text-slate-100 flex items-center gap-2">
                    <span className="text-sky-400">/{mp.mount}</span>
                  </td>
                  <td className="py-2.5 px-4">
                    <span className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] font-medium ${
                      isStreaming 
                        ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20' 
                        : 'bg-slate-800 text-slate-400 border border-slate-700'
                    }`}>
                      {isStreaming ? (
                        <>
                          <CheckCircle2 className="w-3 h-3 text-emerald-400" />
                          STREAMING
                        </>
                      ) : (
                        <>
                          <Clock className="w-3 h-3 text-slate-400" />
                          IDLE
                        </>
                      )}
                    </span>
                  </td>
                  <td className="py-2.5 px-4 text-slate-400">
                    {mp.source_ip || 'None'}
                  </td>
                  <td className="py-2.5 px-4 text-slate-200">
                    <span className="font-semibold text-sky-400">{mp.connected_clients}</span> rovers
                  </td>
                  <td className="py-2.5 px-4 text-slate-300">
                    {formatBytes(mp.total_bytes)}
                  </td>
                  <td className="py-2.5 px-4 text-slate-300">
                    {mp.total_packets.toLocaleString()}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {/* Add Mountpoint Modal */}
      {showModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4">
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 w-full max-w-md shadow-2xl">
            <h3 className="font-bold text-base text-slate-100 mb-4 flex items-center gap-2">
              <Plus className="w-5 h-5 text-sky-400" />
              Register New NTRIP Mountpoint
            </h3>

            {errorMsg && (
              <div className="p-3 mb-4 rounded-lg bg-rose-500/10 border border-rose-500/30 text-rose-400 text-xs">
                {errorMsg}
              </div>
            )}

            <form onSubmit={handleCreate} className="space-y-4 text-xs font-sans">
              <div>
                <label className="block text-slate-400 mb-1">Mountpoint Identifier (e.g. ROOF_BASE)</label>
                <input
                  type="text"
                  required
                  placeholder="BASE02"
                  value={newMount.identifier}
                  onChange={(e) => setNewMount({ ...newMount, identifier: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 focus:outline-none focus:border-sky-500 font-mono"
                />
              </div>

              <div>
                <label className="block text-slate-400 mb-1">Source Ingestion Password</label>
                <input
                  type="password"
                  required
                  placeholder="secret"
                  value={newMount.mount_password}
                  onChange={(e) => setNewMount({ ...newMount, mount_password: e.target.value })}
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 focus:outline-none focus:border-sky-500 font-mono"
                />
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-slate-400 mb-1">Latitude (°)</label>
                  <input
                    type="number"
                    step="0.000001"
                    required
                    value={newMount.latitude}
                    onChange={(e) => setNewMount({ ...newMount, latitude: parseFloat(e.target.value) })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 focus:outline-none focus:border-sky-500 font-mono"
                  />
                </div>
                <div>
                  <label className="block text-slate-400 mb-1">Longitude (°)</label>
                  <input
                    type="number"
                    step="0.000001"
                    required
                    value={newMount.longitude}
                    onChange={(e) => setNewMount({ ...newMount, longitude: parseFloat(e.target.value) })}
                    className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-slate-100 focus:outline-none focus:border-sky-500 font-mono"
                  />
                </div>
              </div>

              <div className="flex items-center justify-end space-x-3 pt-4 border-t border-slate-800">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="px-4 py-2 text-xs font-medium text-slate-400 hover:text-white transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={submitting}
                  className="px-4 py-2 text-xs font-semibold text-white bg-sky-600 hover:bg-sky-500 rounded-lg transition"
                >
                  {submitting ? 'Creating...' : 'Register Mountpoint'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
