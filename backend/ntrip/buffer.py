"""
Asynchronous Broadcast Hub and Ring Buffer for NTRIP Caster Mountpoints.
Multiplexes binary RTCM streams from 1 Source (Server) to N Subscribers (Clients)
with isolated per-client backpressure queues to ensure a slow client does not block others.
"""

import asyncio
import logging
from typing import Set, Dict, Any, Optional

logger = logging.getLogger("ntrip.buffer")

class ClientSubscription:
    """Represents an active client socket subscriber to a mountpoint."""
    def __init__(self, client_id: str, writer: asyncio.StreamWriter, user_agent: str, client_ip: str):
        self.client_id = client_id
        self.writer = writer
        self.user_agent = user_agent
        self.client_ip = client_ip
        self.queue: asyncio.Queue[bytes] = asyncio.Queue(maxsize=100)
        self.bytes_sent = 0
        self.packets_sent = 0
        self.dropped_packets = 0
        self.is_active = True
        self.worker_task: Optional[asyncio.Task] = None

    async def start_worker(self):
        """Dedicated writer task for this client."""
        try:
            while self.is_active:
                chunk = await self.queue.get()
                if chunk is None:  # Sentinel to terminate
                    break
                try:
                    self.writer.write(chunk)
                    await self.writer.drain()
                    self.bytes_sent += len(chunk)
                    self.packets_sent += 1
                except (ConnectionResetError, BrokenPipeError, asyncio.CancelledError):
                    self.is_active = False
                    break
                finally:
                    self.queue.task_done()
        except Exception as e:
            logger.debug(f"Client {self.client_id} worker closed: {e}")
        finally:
            self.is_active = False

    def enqueue(self, data: bytes):
        """Non-blocking put into client queue; drops if queue is full."""
        if not self.is_active:
            return
        try:
            self.queue.put_nowait(data)
        except asyncio.QueueFull:
            self.dropped_packets += 1


class MountpointStreamBuffer:
    """
    Maintains active clients and broadcast queue for a single mountpoint.
    """
    def __init__(self, mountpoint: str):
        self.mountpoint = mountpoint
        self.subscribers: Dict[str, ClientSubscription] = {}
        self.source_connected = False
        self.source_ip: Optional[str] = None
        self.total_bytes_in = 0
        self.total_packets_in = 0

    def add_client(self, client: ClientSubscription):
        self.subscribers[client.client_id] = client
        client.worker_task = asyncio.create_task(client.start_worker())

    def remove_client(self, client_id: str):
        if client_id in self.subscribers:
            sub = self.subscribers.pop(client_id)
            sub.is_active = False
            try:
                sub.queue.put_nowait(None)  # Sentinel
            except asyncio.QueueFull:
                pass
            if sub.worker_task and not sub.worker_task.done():
                sub.worker_task.cancel()

    def broadcast(self, raw_frame_bytes: bytes):
        """Pushes data frame to all active subscribers."""
        self.total_bytes_in += len(raw_frame_bytes)
        self.total_packets_in += 1

        inactive_ids = []
        for cid, sub in self.subscribers.items():
            if sub.is_active:
                sub.enqueue(raw_frame_bytes)
            else:
                inactive_ids.append(cid)

        for cid in inactive_ids:
            self.remove_client(cid)

    def close_all(self):
        """Closes all client connections when mountpoint stops."""
        for cid in list(self.subscribers.keys()):
            self.remove_client(cid)
