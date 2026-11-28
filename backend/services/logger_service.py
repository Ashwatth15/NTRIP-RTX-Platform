"""
Time-Tagged System and Security Event Logger Service.
Maintains fast in-memory circular buffer for real-time streaming,
persists logs to SQLite/PostgreSQL asynchronously, and provides CSV/JSON export.
"""

from collections import deque
from datetime import datetime, timezone
import json
import csv
import io
import asyncio
from typing import List, Dict, Any, Optional

from backend.database import AsyncSessionLocal
from backend.models.log import SystemLog

class LoggerService:
    def __init__(self, max_buffer_size: int = 500):
        self.buffer = deque(maxlen=max_buffer_size)
        self._write_queue: asyncio.Queue[Dict[str, Any]] = asyncio.Queue()
        self._worker_task: Optional[asyncio.Task] = None

    def start(self):
        """Starts background task to persist logs in DB."""
        if not self._worker_task or self._worker_task.done():
            self._worker_task = asyncio.create_task(self._db_writer_worker())

    def stop(self):
        if self._worker_task and not self._worker_task.done():
            self._worker_task.cancel()

    def add_log(
        self,
        level: str,
        component: str,
        message: str,
        mountpoint: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None
    ):
        """Appends log entry into memory buffer and enqueues for DB persistence."""
        now = datetime.now(timezone.utc)
        entry = {
            "timestamp": now.isoformat() + "Z",
            "level": level.upper(),
            "component": component.upper(),
            "mountpoint": mountpoint,
            "message": message,
            "metadata": metadata or {}
        }
        self.buffer.append(entry)

        try:
            self._write_queue.put_nowait(entry)
        except asyncio.QueueFull:
            pass

    async def _db_writer_worker(self):
        """Asynchronously writes queued logs to the database in batches."""
        while True:
            try:
                entry = await self._write_queue.get()
                async with AsyncSessionLocal() as session:
                    log_record = SystemLog(
                        timestamp=datetime.fromisoformat(entry["timestamp"].replace("Z", "")),
                        log_level=entry["level"],
                        component=entry["component"],
                        mountpoint=entry["mountpoint"],
                        message=entry["message"],
                        metadata_json=json.dumps(entry["metadata"]) if entry["metadata"] else None
                    )
                    session.add(log_record)
                    await session.commit()
                self._write_queue.task_done()
            except asyncio.CancelledError:
                break
            except Exception:
                await asyncio.sleep(0.5)

    def get_recent_logs(
        self,
        component: Optional[str] = None,
        level: Optional[str] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Retrieves recent logs with filtering from memory buffer."""
        filtered = list(self.buffer)
        if component:
            comp_upper = component.upper()
            filtered = [l for l in filtered if l["component"] == comp_upper]
        if level:
            lvl_upper = level.upper()
            filtered = [l for l in filtered if l["level"] == lvl_upper]

        # Return latest entries first
        return filtered[-limit:][::-1]

    def export_csv(self) -> str:
        """Exports all buffered logs as a formatted CSV string."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Timestamp", "Level", "Component", "Mountpoint", "Message", "Metadata"])
        for item in self.buffer:
            writer.writerow([
                item["timestamp"],
                item["level"],
                item["component"],
                item.get("mountpoint") or "",
                item["message"],
                json.dumps(item.get("metadata", {}))
            ])
        return output.getvalue()

    def export_json(self) -> str:
        """Exports all buffered logs as a JSON string."""
        return json.dumps(list(self.buffer), indent=2)

# Global singleton
logger_service = LoggerService()
