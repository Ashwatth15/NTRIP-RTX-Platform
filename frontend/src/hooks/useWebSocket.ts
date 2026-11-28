import { useState, useEffect, useRef } from 'react';
import { TelemetryPayload } from '../types/telemetry';

export function useWebSocket() {
  const [telemetry, setTelemetry] = useState<TelemetryPayload | null>(null);
  const [isConnected, setIsConnected] = useState(false);
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    let timeoutId: any;

    const connect = () => {
      const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
      const host = window.location.host;
      const wsUrl = `${protocol}//${host}/ws/telemetry`;

      const ws = new WebSocket(wsUrl);
      wsRef.current = ws;

      ws.onopen = () => {
        setIsConnected(true);
      };

      ws.onmessage = (event) => {
        try {
          const parsed = JSON.parse(event.data);
          if (parsed.type === 'TELEMETRY_UPDATE') {
            setTelemetry(parsed.data);
          }
        } catch (e) {
          console.error('Error parsing telemetry JSON:', e);
        }
      };

      ws.onclose = () => {
        setIsConnected(false);
        // Attempt reconnection in 2 seconds
        timeoutId = setTimeout(connect, 2000);
      };

      ws.onerror = () => {
        ws.close();
      };
    };

    connect();

    return () => {
      clearTimeout(timeoutId);
      if (wsRef.current) {
        wsRef.current.close();
      }
    };
  }, []);

  return { telemetry, isConnected };
}
