"""Chrome Native Messaging bridge."""

import asyncio
import json
import logging
import struct
import sys
from typing import Any, Optional
from uuid import uuid4

logger = logging.getLogger(__name__)


class ChromeBridgeError(Exception):
    """Chrome bridge communication error."""
    pass


class ChromeBridge:
    """Handles communication with Chrome extension via native messaging."""
    
    def __init__(self):
        self.connected = False
        self.pending_requests: dict[str, asyncio.Future] = {}
        self.message_queue: list[dict] = []
        self.max_queue_size = 100
        self._read_task: Optional[asyncio.Task] = None
    
    async def connect(self) -> None:
        """Establish connection to Chrome extension."""
        logger.info("Connecting to Chrome extension...")
        
        # Start reading messages from stdin
        self._read_task = asyncio.create_task(self._read_messages())
        
        self.connected = True
        logger.info("Connected to Chrome extension")
    
    async def disconnect(self) -> None:
        """Gracefully disconnect from extension."""
        if self._read_task:
            self._read_task.cancel()
            try:
                await self._read_task
            except asyncio.CancelledError:
                pass
        
        self.connected = False
        logger.info("Disconnected from Chrome extension")
    
    async def handshake(self, auth: dict[str, Any]) -> dict[str, Any]:
        """Perform handshake with extension."""
        response = await self.send_command("HANDSHAKE", {
            "authToken": auth.get("authToken"),
            "userId": auth.get("userId"),
            "serverVersion": "1.0.0"
        })
        
        if not response.get("success"):
            raise ChromeBridgeError("Handshake failed")
        
        return response.get("result", {})
    
    async def send_command(
        self,
        command: str,
        params: dict[str, Any],
        timeout: float = 30.0
    ) -> dict[str, Any]:
        """Send command to extension and wait for response."""
        if not self.connected:
            raise ChromeBridgeError("Not connected to extension")
        
        request_id = str(uuid4())
        message = {
            "type": command,
            "requestId": request_id,
            "params": params
        }
        
        # Create future for response
        future = asyncio.Future()
        self.pending_requests[request_id] = future
        
        try:
            # Send message
            await self._write_message(message)
            
            # Wait for response with timeout
            response = await asyncio.wait_for(future, timeout=timeout)
            
            if not response.get("success"):
                error = response.get("error", {})
                raise ChromeBridgeError(
                    f"{error.get('name', 'UNKNOWN_ERROR')}: "
                    f"{error.get('message', 'Unknown error')}"
                )
            
            return response
        
        finally:
            # Clean up
            self.pending_requests.pop(request_id, None)
    
    async def _read_messages(self) -> None:
        """Read messages from stdin (Chrome native messaging)."""
        try:
            while True:
                # Read message length (4 bytes, little-endian)
                length_bytes = await asyncio.get_event_loop().run_in_executor(
                    None, sys.stdin.buffer.read, 4
                )
                
                if not length_bytes:
                    break
                
                message_length = struct.unpack("=I", length_bytes)[0]
                
                # Read message
                message_bytes = await asyncio.get_event_loop().run_in_executor(
                    None, sys.stdin.buffer.read, message_length
                )
                
                if not message_bytes:
                    break
                
                # Parse message
                message = json.loads(message_bytes.decode("utf-8"))
                await self._handle_message(message)
        
        except Exception as e:
            logger.error(f"Error reading messages: {e}")
            self.connected = False
    
    async def _write_message(self, message: dict[str, Any]) -> None:
        """Write message to stdout (Chrome native messaging)."""
        message_json = json.dumps(message)
        message_bytes = message_json.encode("utf-8")
        message_length = len(message_bytes)
        
        # Write length prefix
        length_bytes = struct.pack("=I", message_length)
        
        await asyncio.get_event_loop().run_in_executor(
            None, sys.stdout.buffer.write, length_bytes
        )
        
        # Write message
        await asyncio.get_event_loop().run_in_executor(
            None, sys.stdout.buffer.write, message_bytes
        )
        
        await asyncio.get_event_loop().run_in_executor(
            None, sys.stdout.buffer.flush
        )
        
        logger.debug(f"Sent message: {message.get('type')}")
    
    async def _handle_message(self, message: dict[str, Any]) -> None:
        """Handle incoming message from extension."""
        request_id = message.get("requestId")
        
        if request_id and request_id in self.pending_requests:
            # Response to our request
            future = self.pending_requests[request_id]
            if not future.done():
                future.set_result(message)
        else:
            # Unsolicited message (event, notification, etc.)
            logger.debug(f"Received unsolicited message: {message.get('type')}")
