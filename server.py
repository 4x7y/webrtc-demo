"""
WebRTC Server for streaming JSON data to a web client
Uses aiortc library for WebRTC implementation
This server only handles WebRTC signaling - static files can be hosted anywhere
"""
import asyncio
import json
import logging
from aiohttp import web
from aiohttp_cors import setup as cors_setup, ResourceOptions
from aiortc import RTCPeerConnection, RTCSessionDescription, RTCDataChannel
from aiortc.contrib.media import MediaPlayer
import time
import random

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Store active peer connections
pcs = set()


async def generate_json_data(channel: RTCDataChannel):
    """Generate and send JSON data periodically through the data channel"""
    logger.info("Starting JSON data generation")
    try:
        counter = 0
        while channel.readyState == "open":
            # Generate sample JSON data
            data = {
                "timestamp": time.time(),
                "counter": counter,
                "random_value": random.randint(1, 100),
                "message": f"Data packet #{counter}",
                "status": "active"
            }
            
            # Send JSON data through the data channel
            message = json.dumps(data)
            channel.send(message)
            logger.info(f"Sent: {message}")
            
            counter += 1
            await asyncio.sleep(1)  # Send data every second
            
    except Exception as e:
        logger.error(f"Error in data generation: {e}")


async def offer(request):
    """Handle WebRTC offer from client"""
    params = await request.json()
    offer = RTCSessionDescription(sdp=params["sdp"], type=params["type"])

    # Create peer connection
    pc = RTCPeerConnection()
    pcs.add(pc)

    @pc.on("connectionstatechange")
    async def on_connectionstatechange():
        logger.info(f"Connection state is {pc.connectionState}")
        if pc.connectionState == "failed" or pc.connectionState == "closed":
            await pc.close()
            pcs.discard(pc)

    @pc.on("datachannel")
    def on_datachannel(channel: RTCDataChannel):
        logger.info(f"Data channel created: {channel.label}, readyState: {channel.readyState}")

        @channel.on("open")
        def on_open():
            logger.info("Data channel opened")
            # Start sending JSON data
            asyncio.create_task(generate_json_data(channel))

        @channel.on("message")
        def on_message(message):
            logger.info(f"Received message from client: {message}")

        @channel.on("close")
        def on_close():
            logger.info("Data channel closed")
        
        # If channel is already open, start sending data immediately
        if channel.readyState == "open":
            logger.info("Data channel already open, starting data generation")
            asyncio.create_task(generate_json_data(channel))

    # Handle offer and create answer
    await pc.setRemoteDescription(offer)
    answer = await pc.createAnswer()
    await pc.setLocalDescription(answer)

    return web.Response(
        content_type="application/json",
        text=json.dumps(
            {"sdp": pc.localDescription.sdp, "type": pc.localDescription.type}
        ),
    )


async def on_shutdown(app):
    """Close all peer connections on shutdown"""
    coros = [pc.close() for pc in pcs]
    await asyncio.gather(*coros)
    pcs.clear()


def create_app():
    """Create and configure the web application with CORS support"""
    app = web.Application()
    app.on_shutdown.append(on_shutdown)
    
    # Add routes
    app.router.add_post("/offer", offer)
    
    # Configure CORS to allow connections from any origin
    cors = cors_setup(app, defaults={
        "*": ResourceOptions(
            allow_credentials=True,
            expose_headers="*",
            allow_headers="*",
            allow_methods=["POST", "GET", "OPTIONS"]
        )
    })
    
    # Add CORS to all routes
    for route in list(app.router.routes()):
        cors.add(route)
    
    logger.info("CORS enabled - static files can be hosted anywhere")
    
    return app


if __name__ == "__main__":
    app = create_app()
    logger.info("Starting WebRTC server on http://localhost:8080")
    web.run_app(app, host="0.0.0.0", port=8080)
