import asyncio
from typing import Set
from fastapi import WebSocket

class ConnectionManager:
    """Manage WebSocket connections for real-time updates"""
    
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.discard(websocket)
    
    async def broadcast(self, message: dict):
        """Send message to all connected clients"""
        if self.active_connections:
            await asyncio.gather(
                *[connection.send_json(message) for connection in self.active_connections],
                return_exceptions=True
            )
    
    async def send_personal(self, message: dict, websocket: WebSocket):
        """Send message to specific client"""
        await websocket.send_json(message)

# Global manager instance
manager = ConnectionManager()
