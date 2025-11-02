# WebRTC JSON Data Stream

## Project Structure

```txt
webrtc_demo/
├── server.py           # Python WebRTC signaling server
├── static/
│   └── index.html     # Standalone web interface (includes embedded JS/CSS)
├── requirements.txt   # Python dependencies
├── start.sh            # Quick start script
└── README.md         # This file
```oject demonstrates real-time JSON data transmission from a Python script to a web browser using WebRTC technology.

## Architecture

This project uses a **separated architecture**:

- **Python Server** (`server.py`): WebRTC signaling server that streams JSON data
- **Static Web Client** (`static/index.html`): Can be hosted anywhere or opened locally as a file

The web client can connect to the Python server from:

- A different web server
- A different machine/network
- Directly opening the HTML file in a browser

## Features

- 🚀 Real-time bidirectional communication using WebRTC
- 📊 Stream JSON data from Python to browser
- 🎨 Beautiful, responsive web interface
- 📈 Live statistics (message count, data rate, uptime)
- 📝 Real-time message logging
- 🔄 Easy connect/disconnect controls
- 🌐 Separated client/server - host static files anywhere

## Project Structure

```txt
webrtc_demo/
├── server.py           # Python WebRTC signaling server
├── webserver.py        # Optional: Simple HTTP server for static files
├── start.sh            # Convenience script to start both servers
├── static/
│   └── index.html     # Standalone web interface (includes embedded JS)
├── requirements.txt   # Python dependencies
└── README.md         # This file
```

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, or Edge)

## Installation

1. **Install Python dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Open HTML File Directly (Easiest)

1. **Start the Python WebRTC server:**

   ```bash
   python server.py
   ```

2. **Open the HTML file directly in your browser:**
   - Simply double-click `static/index.html`, or
   - Use File → Open in your browser, or
   - Run: `open static/index.html` (macOS) / `xdg-open static/index.html` (Linux)

3. **Enter the server URL** (default: `http://localhost:8080`) and click "Connect"

### Option 2: Host Static Files on Any Web Server

1. **Start the WebRTC server:**

   ```bash
   python server.py
   ```

2. **Host static files on any web server:**

   ```bash
   # Option A: Python's built-in server
   cd static && python -m http.server 8000
   
   # Option B: Any other web server (nginx, Apache, Caddy, etc.)
   # Option C: Deploy to GitHub Pages, Netlify, Vercel, etc.
   ```

3. **Open in browser** and configure the server URL if needed

### Data Format

The server sends JSON data every second:

```json
{
  "timestamp": 1762039249.374271,
  "counter": 0,
  "random_value": 72,
  "message": "Data packet #0",
  "status": "active"
}
```

## How It Works

**Server Side (Python):**

- Uses `aiortc` for WebRTC implementation with CORS enabled
- Uses `aiohttp` for the signaling server
- Creates WebRTC peer connections
- Establishes data channels for sending JSON data
- Generates and sends JSON data every second

**Client Side (JavaScript):**

- Can run from any origin (different server, local file, etc.)
- Creates WebRTC peer connection to signaling server
- Establishes data channel for receiving data
- Parses incoming JSON messages
- Updates UI with real-time data and statistics

## Customization

### Modify Data Generation

Edit the `generate_json_data()` function in `server.py` to customize the JSON data being sent:

```python
data = {
    "timestamp": time.time(),
    "counter": counter,
    "your_custom_field": "your_value",
    # Add more fields as needed
}
```

### Change Data Frequency

Modify the sleep interval in `server.py`:

```python
await asyncio.sleep(1)  # Change 1 to desired seconds
```

### Customize UI

Edit `static/index.html` to modify the appearance and layout of the web interface.

## Troubleshooting

### Connection Issues

- Ensure the Python server is running
- Check that port 8080 is not being used by another application
- Verify your firewall settings allow connections on port 8080

### Dependencies Issues

- Make sure you're using Python 3.7+
- Try upgrading pip: `pip install --upgrade pip`
- Install dependencies with: `pip install --upgrade -r requirements.txt`

### Browser Compatibility

- Use a modern browser with WebRTC support
- Check browser console for JavaScript errors
- Ensure your browser allows WebRTC connections to localhost

## Technologies Used

- **Python**: Backend server
- **aiortc**: Python WebRTC implementation
- **aiohttp**: Async HTTP server
- **WebRTC**: Real-time communication protocol
- **JavaScript**: Frontend client
- **HTML/CSS**: Web interface

## License

This is a demo project for educational purposes.

## Future Enhancements

- Add authentication
- Support multiple concurrent connections
- Add video/audio streaming capabilities
- Implement data persistence
- Add configurable data sources
- Deploy to cloud hosting

## Contributing

Feel free to fork this project and submit pull requests with improvements!
