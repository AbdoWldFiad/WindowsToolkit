# Windows Toolkit

**A lightweight Windows background automation and system monitoring toolkit built with Python, Batch, and PowerShell.**

Windows Toolkit provides a collection of background services for monitoring system performance, checking application availability, and optionally managing automated backups.

It includes a desktop dashboard for viewing system statistics and centralized controls for starting and stopping background services.

---

## Features

### System Monitoring

- CPU usage monitoring.
- RAM usage and utilization.
- Disk usage and available space.
- Network traffic statistics.
- Internet connectivity checks.
- Running process count.
- NVIDIA GPU monitoring (when `nvidia-smi` is available).

### Application Watchdog

- Monitor selected applications.
- Check whether configured processes are running.
- Record application availability.
- Configurable monitoring intervals.

### Automatic Backups (Optional)

- Scheduled file backups.
- Incremental copying of changed files.
- Preservation of directory structure.
- Configurable backup sources and destination.

### Logging (Optional)

- Service activity logs.
- Error reporting.
- Rotating log files.
- Configurable logging settings.

### Desktop Dashboard

- Live CPU and RAM readings.
- Disk usage.
- GPU utilization and temperature (when supported).
- Network statistics.
- Internet connectivity status.
- Running process count.

### Background Operation

- Run monitoring services without visible console windows.
- Centralized start and stop controls.
- Optional Windows login startup through Task Scheduler.

---

## Project Structure


```
WindowsToolkit/
│
├── toolkit.py
├── config.json
├── README.md
├── start.bat
├── stop.bat
├── install-startup.ps1
│
├── services/
│   ├── common.py
│   ├── monitor.py
│   ├── watchdog.py
│   └── backup.py
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   └── status.json
│
├── logs/
│
└── backups/
```

---

## Requirements

- Windows 10 or Windows 11.
- Python 3.10 or newer recommended.
- Python added to Windows PATH.
- Tkinter for the desktop dashboard.
- `psutil` Python package.

### Installation


```BASH
git clone 
cd WindowsToolkit
./start.bat
pip install psutil Tkinter
```

---

## Configuration

The toolkit uses `config.json` to control its behavior.

Example configuration:

```json
{
  "monitor_interval": 5,

  "features": {
    "logging": false,
    "backups": false,
    "watchdog": true,
    "gpu_monitoring": true
  },

  "backup_interval_minutes": 60,

  "backup_sources": [],

  "backup_destination": "C:\\WindowsToolkit\\backups",

  "watchdog": {
    "enabled": true,
    "check_interval": 20,
    "applications": []
  }
}
```

### Available settings

|Setting|Description|
|---|---|
|`monitor_interval`|Monitoring refresh interval in seconds|
|`logging`|Enables or disables file logging|
|`backups`|Enables or disables automatic backups|
|`watchdog`|Enables or disables application monitoring|
|`gpu_monitoring`|Enables or disables GPU monitoring|
|`backup_interval_minutes`|Backup frequency|
|`backup_sources`|Directories to back up|
|`backup_destination`|Backup storage location|
|`check_interval`|Watchdog check frequency|

### Configure an application watchdog

Example:


```json
"applications": [
  {
    "name": "Notepad",
    "process": "notepad.exe",
    "enabled": true
  }
]
```

The watchdog checks whether the configured application is running. It does not automatically restart applications.

---

## Running the Toolkit

### Method 1: Batch launcher

Double-click:

```
start.bat
```

Or run:

```
./start.bat
```

This launches the background services and opens the desktop dashboard.

### Method 2: Manual startup

From the project root:

```bash
python toolkit.py start
```

### Open the dashboard separately


```bash
python dashboard/dashboard.py
```

### Stop the toolkit

Double-click:

```
stop.bat
```

Or execute:

```
./stop.bat
```

The controller sends a shutdown signal to the background services.

The dashboard remains open until manually closed.

---

## Running Individual Services

Individual services can also be tested separately.

|Service|Command|
|---|---|
|Main controller|`python toolkit.py start`|
|Hardware monitor|`python services/monitor.py`|
|Application watchdog|`python services/watchdog.py`|
|Backup service|`python services/backup.py`|
|Desktop dashboard|`python dashboard/dashboard.py`|
|Stop controller|`python toolkit.py stop`|

**Important:** Do not manually launch individual services while the main controller is already running. The current controller does not prevent duplicate service instances.

---

## Automatic Windows Startup

The toolkit can optionally launch when you sign in to Windows.

Open PowerShell inside the project root and execute:

```powershell
powershell -ExecutionPolicy Bypass -File .\install-startup.ps1
```

This registers a Windows Task Scheduler task named:

text

```
WindowsToolkit
```

The task runs under your normal user account.

### Remove automatic startup

Execute:

powershell

```
Unregister-ScheduledTask -TaskName "WindowsToolkit" -Confirm:$false
```

Removing the scheduled task does not uninstall the toolkit.

---

## Logs and Data

### Logs

When logging is enabled, service logs are stored in:

text

```
logs/
```

When logging is disabled, the toolkit should not create service log files.

### Monitoring data

The dashboard reads the latest monitoring information from:

text

```
data/status.json
```

This is live monitoring state, not a historical log.

### Backups

When automatic backups are enabled, copied files are stored in:

text

```
backups/
```

Backups are disabled by default.

The current backup implementation is incremental and does not provide historical file versions or automatic retention cleanup.

---

## GPU Compatibility

NVIDIA GPU monitoring uses:

text

```
nvidia-smi
```

Supported readings include:

- GPU utilization.
- GPU memory usage.
- Total GPU memory.
- GPU temperature.

If NVIDIA monitoring is unavailable, the dashboard displays `N/A`.

AMD and Intel GPU support is not currently implemented.

CPU temperature monitoring is also not currently implemented.

---
## Safety and Privacy

- The toolkit runs using normal user permissions.
- It does not intentionally modify Windows registry settings.
- It does not intentionally delete personal files.
- Backups are disabled by default.
- Logging is disabled by default.
- The watchdog only checks configured application processes.
- Automatic application restarting is not enabled.
- Monitoring data is stored locally.

Review configuration settings before enabling backups or automatic startup.

---

## Current Limitations

Windows Toolkit  is an initial implementation.

The following improvements are planned:

- Centralized process tracking.
- Duplicate-instance prevention.
- Verified graceful shutdown.
- Application crash detection.
- Optional application restart policies.
- Versioned backups.
- Backup restoration.
- AMD and Intel GPU monitoring.
- CPU temperature monitoring.
- Historical performance graphs.
- Improved dashboard controls.


---

## Acknowledgment

This project was developed as a learning exercise in systems monitoring.  
AI assistance (ChatGPT) was used to explore architectural improvements, optimization strategies, and design refinements. All implementation decisions and final structure were reviewed and integrated manually.
