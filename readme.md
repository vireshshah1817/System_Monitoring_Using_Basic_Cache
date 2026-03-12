# 🖥️ System Resource Monitor

A lightweight, real-time system monitoring dashboard built with Flask and Bootstrap. This project demonstrates backend optimization by implementing a **custom caching layer** and utilizing **system environment configurations** to manage application behavior safely and efficiently.

## ✨ Features

* **Real-Time Hardware Metrics:** Monitors host CPU usage, RAM availability, and free disk space using Python's `psutil`.
* **Custom Caching Mechanism:** Prevents server overload by caching expensive hardware polling requests.
* **System Configuration Driven:** Uses environment variables to dynamically configure the cache timeout duration without altering the source code.
* **Asynchronous UI:** A responsive Bootstrap 5 frontend that polls the backend API asynchronously, featuring visual progress bars and dynamic cache-status indicators.

---

## 🏗️ Architecture & Engineering

To ensure the server isn't overwhelmed by constant hardware queries from the client, this application implements an in-memory dictionary caching mechanism. 



**How it works:**
1. The client requests `/api/stats`.
2. The server checks the dictionary cache. 
3. If the cache is **fresh** (within the configured timeout), it serves the data from memory.
4. If the cache is **stale** or missing, it queries the hardware via `psutil`, updates the cache, and returns the fresh data.

---

## 🚀 Getting Started

### Prerequisites
* Python 3.7+
* A virtual environment (recommended)

### Installation

1. **Clone or create the project directory:**
   ```bash
   git clone [PASTE_THE_URL_HERE]
   cd sys_monitor

2. **Set-up a python virtual enviornment:**
   ```bash
   python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt

4. **Run the application:**
   ```bash
   python app.py

