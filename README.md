# Linux Server Sentinel 🛡️

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-yellow)
![Platform](https://img.shields.io/badge/Platform-Linux-lightgrey)

**Linux Server Sentinel** is an automated toolkit designed for System Administrators and DevOps Engineers. It streamlines the process of server hardening and establishes a lightweight, real-time monitoring agent with Telegram alerts.

This project demonstrates **Infrastructure as Code (IaC)** principles by automating routine security tasks and service deployment.

## 🚀 Key Features

### 1. Server Hardening (`setup.sh`)
* **Automatic Updates:** System-wide package upgrade.
* **Firewall Configuration (UFW):** Strict ruleset (deny incoming, allow outgoing), open ports 22/80/443.
* **Intrusion Prevention:** Installation and configuration of **Fail2Ban**.
* **Security Checks:** Root privilege verification.

### 2. Monitoring Daemon (`monitor.py`)
* **Real-time Metrics:** Tracks CPU, RAM, and Disk usage via `psutil`.
* **Instant Alerts:** Sends notifications to Telegram via API when thresholds are breached.
* **Configurable Thresholds:** easy-to-change limits via `.env` file.

### 3. System Integration (`sentinel.service`)
* **Background Execution:** Runs as a native systemd service.
* **Auto-Healing:** Automatically restarts if the process crashes.
* **Logging:** Integrated with `journalctl` for centralized log management.

---

## 🛠️ Installation

### Prerequisites
* Ubuntu / Debian-based Linux distribution.
* Root (sudo) access.

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/MarkMercurius/sysadmin-automation-toolkit.git](https://github.com/MarkMercurius/sysadmin-automation-toolkit.git)
   cd sysadmin-automation-toolkit
