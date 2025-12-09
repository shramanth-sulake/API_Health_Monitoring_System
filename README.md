# API Health Monitoring System

A real-time API health monitoring system built with **Python (FastAPI)** backend and **React (Vite)** frontend.

![API Health Monitor](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![React](https://img.shields.io/badge/React-18-61dafb)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green)

## Features

- ✅ **Real-time Monitoring**: Automatically checks API health at configurable intervals
- ✅ **Beautiful Dashboard**: Modern, responsive UI with gradient design and animations
- ✅ **Detailed Metrics**: Track response time, status codes, and error messages
- ✅ **Easy Configuration**: JSON-based configuration for monitored APIs
- ✅ **Async Architecture**: Non-blocking API health checks using async/await
- ✅ **RESTful API**: Clean REST endpoints for health data

## Screenshots

The dashboard displays real-time health status for all monitored APIs with:
- Status badges (UP/DOWN/ERROR)
- Response times in milliseconds
- HTTP status codes
- Last checked timestamps
- Error messages when APIs fail

## Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI
- **httpx**: Async HTTP client for API health checks
- **APScheduler**: Background task scheduler for periodic checks
- **Pydantic**: Data validation using Python type annotations

### Frontend
- **React**: UI library for building interactive interfaces
- **Vite**: Next-generation frontend build tool
- **Vanilla CSS**: Custom styling with gradients and animations

## Project Structure

```
API_health/
├── backend/
│   ├── main.py           # FastAPI application
│   ├── monitor.py        # Health checking logic
│   ├── scheduler.py      # Periodic task scheduler
│   ├── config.json       # API configuration
│   └── requirements.txt  # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx           # Main dashboard
│   │   ├── components/
│   │   │   └── StatusCard.jsx # Status card component
│   │   └── index.css         # Styling
│   └── package.json
└── .gitignore
```

## Installation & Setup

### Prerequisites
- Python 3.13+
- Node.js 18+
- npm or yarn

### Backend Setup

1. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r backend/requirements.txt
   ```

3. **Configure APIs to monitor:**
   Edit `backend/config.json` to add your APIs:
   ```json
   {
     "apis": [
       {
         "name": "Your API Name",
         "url": "https://your-api.com/endpoint",
         "method": "GET",
         "timeout": 5
       }
     ],
     "check_interval_seconds": 30
   }
   ```

4. **Start the backend server:**
   ```bash
   python backend/main.py
   ```
   Backend will run on `http://localhost:8000`

### Frontend Setup

1. **Install Node dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start the development server:**
   ```bash
   npm run dev
   ```
   Frontend will run on `http://localhost:5173`

## Usage

1. Start both backend and frontend servers (see setup instructions above)
2. Open your browser and navigate to `http://localhost:5173`
3. The dashboard will automatically display the health status of all configured APIs
4. The dashboard refreshes every 10 seconds to show real-time updates

## API Endpoints

The backend provides the following REST endpoints:

- `GET /` - Root endpoint with API information
- `GET /api/health` - Get health status of all monitored APIs
- `GET /api/status/{api_name}` - Get health status of a specific API
- `GET /api/config` - Get current monitoring configuration
- `GET /docs` - Interactive API documentation (Swagger UI)

## Configuration

### Backend Configuration (`backend/config.json`)

```json
{
  "apis": [
    {
      "name": "API Name",        // Friendly name for the API
      "url": "https://...",      // API endpoint URL
      "method": "GET",           // HTTP method (GET, POST, etc.)
      "timeout": 5               // Request timeout in seconds
    }
  ],
  "check_interval_seconds": 30   // How often to check APIs (in seconds)
}
```

### Frontend Configuration

The frontend polls the backend every 10 seconds. To change this interval, modify the `setInterval` value in `frontend/src/App.jsx`:

```javascript
const interval = setInterval(fetchHealthStatus, 10000); // 10 seconds
```

## Development

### Adding New APIs to Monitor

1. Edit `backend/config.json`
2. Add a new API object to the `apis` array
3. Restart the backend server
4. The new API will automatically appear on the dashboard

### Customizing the UI

- **Colors**: Edit CSS variables in `frontend/src/index.css`
- **Layout**: Modify grid settings in the `.dashboard` class
- **Polling Interval**: Change the interval in `frontend/src/App.jsx`

## Production Deployment

### Backend

For production, use a production-grade ASGI server:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend

Build the production bundle:

```bash
cd frontend
npm run build
```

Serve the `dist` folder using a web server like Nginx or deploy to platforms like Vercel, Netlify, or AWS S3.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Built with ❤️ by Shramanth Sulake
