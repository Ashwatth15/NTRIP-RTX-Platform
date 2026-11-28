import React, { useEffect, useRef } from 'react';
import L from 'leaflet';
import { MapPin, Navigation, Compass } from 'lucide-react';
import { RoverClient, MountpointStatus } from '../types/telemetry';

interface MapViewProps {
  mountpoints: MountpointStatus[];
  rovers: RoverClient[];
}

export const MapView: React.FC<MapViewProps> = ({ mountpoints, rovers }) => {
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const baseMarkersRef = useRef<{ [key: string]: L.Marker }>({});
  const roverMarkersRef = useRef<{ [key: string]: L.Marker }>({});

  useEffect(() => {
    if (!mapContainerRef.current || mapInstanceRef.current) return;

    // Default center at New Delhi coordinates (or initial base location)
    const initialLat = 28.6139;
    const initialLon = 77.2090;

    const map = L.map(mapContainerRef.current, {
      center: [initialLat, initialLon],
      zoom: 16,
      zoomControl: true,
      attributionControl: false
    });

    // Dark Mode CartoDB tiles for sleek engineering look
    L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
      maxZoom: 19
    }).addTo(map);

    mapInstanceRef.current = map;

    return () => {
      map.remove();
      mapInstanceRef.current = null;
    };
  }, []);

  // Update Base Station Markers
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    mountpoints.forEach((mp) => {
      const pos = mp.base_position;
      if (!pos || !pos.lat || !pos.lon) return;

      const baseIcon = L.divIcon({
        className: 'custom-base-icon',
        html: `
          <div class="relative flex items-center justify-center">
            <span class="absolute w-8 h-8 bg-sky-500/30 rounded-full animate-ping"></span>
            <div class="w-8 h-8 bg-sky-600 border-2 border-white rounded-full flex items-center justify-center shadow-lg text-white font-bold text-xs">
              📡
            </div>
          </div>
        `,
        iconSize: [32, 32],
        iconAnchor: [16, 16]
      });

      if (baseMarkersRef.current[mp.mount]) {
        baseMarkersRef.current[mp.mount].setLatLng([pos.lat, pos.lon]);
      } else {
        const marker = L.marker([pos.lat, pos.lon], { icon: baseIcon }).addTo(map);
        marker.bindPopup(`
          <div class="text-slate-900 font-sans p-1">
            <strong class="text-sky-700 font-bold block text-sm">Base Station: /${mp.mount}</strong>
            <div class="text-xs mt-1 space-y-0.5">
              <div><strong>Format:</strong> RTCM 3.3 (Msg 1005 ARP)</div>
              <div><strong>Lat:</strong> ${pos.lat.toFixed(6)}°</div>
              <div><strong>Lon:</strong> ${pos.lon.toFixed(6)}°</div>
              <div><strong>Alt:</strong> ${pos.alt.toFixed(2)} m</div>
              <div><strong>Clients:</strong> ${mp.connected_clients}</div>
            </div>
          </div>
        `);
        baseMarkersRef.current[mp.mount] = marker;
      }
    });
  }, [mountpoints]);

  // Update Rover Markers
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    // Track active rover ids
    const activeRoverIds = new Set<string>();

    rovers.forEach((rover) => {
      if (rover.latitude === null || rover.longitude === null) return;
      activeRoverIds.add(rover.client_id);

      const isFix = rover.fix_quality === 4;
      const fixColor = isFix ? 'bg-emerald-500' : 'bg-amber-500';

      const roverIcon = L.divIcon({
        className: 'custom-rover-icon',
        html: `
          <div class="relative flex items-center justify-center">
            <span class="absolute w-6 h-6 ${isFix ? 'bg-emerald-500/30' : 'bg-amber-500/30'} rounded-full animate-pulse"></span>
            <div class="w-7 h-7 ${fixColor} border-2 border-white rounded-full flex items-center justify-center shadow-lg text-white text-xs font-bold">
              🚗
            </div>
          </div>
        `,
        iconSize: [28, 28],
        iconAnchor: [14, 14]
      });

      if (roverMarkersRef.current[rover.client_id]) {
        roverMarkersRef.current[rover.client_id].setLatLng([rover.latitude, rover.longitude]);
      } else {
        const marker = L.marker([rover.latitude, rover.longitude], { icon: roverIcon }).addTo(map);
        roverMarkersRef.current[rover.client_id] = marker;
      }

      // Update popup content dynamically
      roverMarkersRef.current[rover.client_id].bindPopup(`
        <div class="text-slate-900 font-sans p-1">
          <strong class="text-emerald-700 font-bold block text-sm">Rover: ${rover.username}</strong>
          <div class="text-xs mt-1 space-y-0.5">
            <div><strong>Mountpoint:</strong> /${rover.mountpoint}</div>
            <div><strong>Fix Mode:</strong> <span class="font-semibold text-emerald-600">${rover.fix_mode} (Q=${rover.fix_quality})</span></div>
            <div><strong>Satellites:</strong> ${rover.satellites ?? 0} sats</div>
            <div><strong>Lat:</strong> ${rover.latitude.toFixed(6)}°</div>
            <div><strong>Lon:</strong> ${rover.longitude.toFixed(6)}°</div>
            <div><strong>Alt:</strong> ${rover.altitude?.toFixed(2) ?? 0} m</div>
          </div>
        </div>
      `);
    });

    // Clean up disconnected rovers
    Object.keys(roverMarkersRef.current).forEach((cid) => {
      if (!activeRoverIds.has(cid)) {
        roverMarkersRef.current[cid].remove();
        delete roverMarkersRef.current[cid];
      }
    });
  }, [rovers]);

  const recentRover = rovers.find(r => r.latitude !== null && r.longitude !== null);

  const focusBase = () => {
    if (mapInstanceRef.current && mountpoints[0]?.base_position) {
      const p = mountpoints[0].base_position;
      mapInstanceRef.current.setView([p.lat, p.lon], 17);
    }
  };

  const focusRover = () => {
    if (mapInstanceRef.current && recentRover?.latitude && recentRover?.longitude) {
      mapInstanceRef.current.setView([recentRover.latitude, recentRover.longitude], 18);
    }
  };

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden flex flex-col shadow-sm">
      <div className="px-4 py-3 border-b border-slate-800 flex items-center justify-between bg-slate-900/80">
        <div className="flex items-center space-x-2">
          <Compass className="w-5 h-5 text-sky-400" />
          <h2 className="font-semibold text-sm text-slate-100">Interactive GIS Position Tracker</h2>
          <span className="text-xs px-2 py-0.5 rounded-full bg-slate-800 text-slate-400 border border-slate-700 font-mono">
            RTCM 1005 + NMEA GGA
          </span>
        </div>
        <div className="flex items-center space-x-2">
          <button
            onClick={focusBase}
            className="px-2.5 py-1 text-xs font-medium text-slate-300 hover:text-white bg-slate-800 hover:bg-slate-700 border border-slate-700 rounded-lg flex items-center gap-1 transition"
          >
            <MapPin className="w-3.5 h-3.5 text-sky-400" />
            Base ARP
          </button>
          <button
            onClick={focusRover}
            disabled={!recentRover}
            className={`px-2.5 py-1 text-xs font-medium rounded-lg flex items-center gap-1 transition border ${
              recentRover 
                ? 'text-emerald-300 bg-emerald-950/60 hover:bg-emerald-900 border-emerald-800' 
                : 'text-slate-500 bg-slate-800/50 border-slate-800 cursor-not-allowed'
            }`}
          >
            <Navigation className="w-3.5 h-3.5 text-emerald-400" />
            Track Rover
          </button>
        </div>
      </div>

      <div className="relative w-full h-[380px]">
        <div ref={mapContainerRef} className="w-full h-full" />
        
        {/* Map Legend Overlay */}
        <div className="absolute bottom-3 left-3 z-[1000] bg-slate-900/90 backdrop-blur border border-slate-800 rounded-lg px-3 py-2 text-xs space-y-1 shadow-lg">
          <div className="flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full bg-sky-500"></span>
            <span className="text-slate-300">Base Station (Msg 1005 ARP)</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full bg-emerald-500"></span>
            <span className="text-slate-300">Rover (NMEA RTK Fixed)</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full bg-amber-500"></span>
            <span className="text-slate-300">Rover (Float / DGPS)</span>
          </div>
        </div>
      </div>
    </div>
  );
};
