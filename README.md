# Cloud Resource Monitor

A system metrics monitoring tool that collects CPU and memory usage from your computer and displays them as live charts in your browser.

## What It Does

This project collects system metrics (CPU and memory usage) every 5 seconds and stores them in a database. You can view these metrics over time through a web dashboard that updates every 10 seconds with real-time charts.

## How It Works

The system has three main parts:

**Collector Script** - Uses psutil to gather CPU and memory metrics from your computer every 5 seconds. It creates a data object with the CPU percentage, memory percentage, and timestamp, then sends it to the API server.

**API Server** - Built with FastAPI, this handles POST requests from the collector (to store new metrics) and GET requests from the frontend (to retrieve all metrics). It uses a Metric object to validate incoming data and stores everything in a SQLite database.

**Database** - Uses SQLite to store metrics persistently across sessions. The database has a metrics table with columns for id, timestamp, cpu, and memory. This is better than storing data in a list because it survives server restarts.

**Frontend Dashboard** - An HTML page that fetches data from the API every 10 seconds, parses it, and displays two line charts (one for CPU, one for memory) using Chart.js.

## Prerequisites

- Python 3.7 or higher
- A web browser

## Installation

1. Clone or download this repository

2. Set up a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install backend dependencies:
```bash
cd backend
pip install -r requirements.txt
```

4. Install collector dependencies:
```bash
cd ../collector
pip install -r requirements.txt
```

## Running the Project

You'll need three separate terminal windows.

**Terminal 1 - Start the API Server:**
```bash
cd backend
uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

**Terminal 2 - Start the Collector:**
```bash
cd collector
python3 collector.py
```

You should see:
```
Status Code: 200
Collected at timestamp: 1766012059.224926
```
This will repeat every 5 seconds.

**Terminal 3 - Open the Dashboard:**

Option 1: If you have VS Code with Live Server extension, right-click `dashboard/index.html` and select "Open with Live Server"

Option 2: Just double-click `dashboard/index.html` to open it in your browser

You should see two charts showing CPU and Memory usage over time. The charts will update automatically every 10 seconds.

## Project Structure

```
cloud-resource-monitor/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── database.py          # SQLite database operations
│   └── requirements.txt
├── collector/
│   ├── collector.py         # Metrics collection script
│   └── requirements.txt
├── dashboard/
│   ├── index.html           # Dashboard page
│   ├── styles.css           # Styling
│   └── app.js               # Chart logic and API calls
└── README.md
```

## Technologies Used

- **FastAPI** - Web framework for building the API
- **SQLite** - Lightweight database for storing metrics
- **psutil** - Python library for collecting system metrics
- **Chart.js** - JavaScript library for creating charts
- **Uvicorn** - ASGI server for running FastAPI

## Troubleshooting

**CORS errors in browser console:** Make sure you added the CORS middleware to main.py

**"Address already in use" error:** Another process is using port 8000. Either stop that process or change the port in uvicorn command

**Charts not updating:** Check that your collector is running and posting data successfully (look for "Status Code: 200")

**Database not persisting:** Make sure you're using SQLite (check that metrics_database.db file exists in the backend folder)