# Import necessary libraries
import os
import time
import psutil
from flask import Flask, jsonify, render_template


# Initialize Flask app
app = Flask(__name__)

# --- System Configuration ---
CACHE_TIMEOUT = int(os.getenv('MONITOR_CACHE_TIMEOUT', 10))  # Cache timeout in seconds

# --- BASIC CACHING MECHANISM ---
# A simple dictionary to hold our cached data and the timestamp of when it was last updated.
system_cache = {
    "data": None,
    "last_updated": 0
}


# Fetch real time system stats using psutil
def get_system_stats():
    return {
        "cpu_percent": psutil.cpu_percent(interval = 0.1),
        "ram_percent": psutil.virtual_memory().percent,
        "disk_free_gb": round(psutil.disk_usage('/').free / (1024 ** 3), 2),
    }


# Returns system stats, utilizing the cache to prevent system overload.
@app.route('/api/stats')
def stats():
    current_time = time.time() # Get the current time

    # Check if we have cached data AND if the data is still fresh (within our timeout)
    if system_cache["data"] and (current_time - system_cache["last_updated"] < CACHE_TIMEOUT):
        source = "Cache"
        data = system_cache["data"]
    else:
        # Data is missing or stale. Fetch fresh data.
        source = "Fresh System Read"
        data = get_system_stats()
        
        # Update the cache
        system_cache["data"] = data
        system_cache["last_updated"] = current_time
    
    # We return the source so you can actually see the cache working in real-time!
    return jsonify({
        "source": source,
        "cache_timeout_seconds": CACHE_TIMEOUT,
        "stats": data
    })


# Home page
@app.route('/')
def index():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug = True, port = 5000)
