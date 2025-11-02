#!/bin/bash
# Start both WebRTC server and web server for local testing

echo "🚀 Starting WebRTC Demo Servers"
echo "================================"
echo ""

# Check if Python is available
if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python not found. Please install Python 3.7+"
    exit 1
fi

# Use python3 if available, otherwise python
PYTHON_CMD="python3"
if ! command -v python3 &> /dev/null; then
    PYTHON_CMD="python"
fi

# Check if required files exist
if [ ! -f "server.py" ]; then
    echo "❌ Error: server.py not found"
    exit 1
fi

if [ ! -f "webserver.py" ]; then
    echo "❌ Error: webserver.py not found"
    exit 1
fi

if [ ! -f "static/index.html" ]; then
    echo "❌ Error: static/index.html not found"
    exit 1
fi

echo "✅ All files found"
echo ""
echo "Starting servers..."
echo ""

# Start WebRTC server in background
echo "▶️  Starting WebRTC server on port 8080..."
$PYTHON_CMD server.py &
SERVER_PID=$!

# Wait a moment for the server to start
sleep 2

# Start web server in background
echo "▶️  Starting web server on port 8000..."
$PYTHON_CMD webserver.py &
WEBSERVER_PID=$!

echo ""
echo "✅ Both servers started!"
echo ""
echo "📊 Server Information:"
echo "   WebRTC Server: http://localhost:8080"
echo "   Web Client:    http://localhost:8000"
echo ""
echo "🌐 Open http://localhost:8000 in your browser"
echo "   and click 'Connect' to start streaming data"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "� Stopping servers..."
    kill $SERVER_PID 2>/dev/null
    kill $WEBSERVER_PID 2>/dev/null
    echo "✅ Servers stopped"
    exit 0
}

# Set trap to cleanup on Ctrl+C
trap cleanup INT TERM

# Wait for processes
wait

