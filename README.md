# Programmer Assessment Q4 (Fixed)

This repository contains a fixed Dash web app for Cobbs Creek Healthcare, LLC Assessment Q4.

## What was fixed
- Filled authors in `pyproject.toml`
- Added required dependencies: `dash`, `pandas`, `numpy`
- Ensured the app runs on **port 10030**
- Rewrote the app to a minimal, fully working Dash example (scatter + table)

## Setup Instructions (Linux, fresh minimal install)

1. **Install Python**
   ```bash
   sudo apt update
   sudo apt install -y python3 python3-venv python3-pip git
   ```

2. **Clone your fork of this repo**
   ```bash
   git clone <your_repo_url>
   cd debugging-q4
   ```

3. **Create and activate a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. **Install dependencies using the fixed `pyproject.toml`**
   ```bash
   pip install .
   ```

   > If you prefer, you can also do:
   > ```bash
   > pip install -e .
   > ```

5. **Run the app**
   ```bash
   python main.py
   ```

6. **Access the app (no port forwarding needed on LAN/Server)**
   - Open a browser to: `http://<your_server_ip>:10030`
   - If running locally on the same machine, use: `http://127.0.0.1:10030`

### Notes
- The app binds to `0.0.0.0` so it is reachable from other devices on the same network (no SSH port forwarding required).
- For a cloud VM, ensure the firewall/security group allows inbound TCP **10030**.

