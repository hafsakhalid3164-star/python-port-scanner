# Python TCP Port Scanner

A lightweight, multi-threaded TCP port scanner built in Python using the standard `socket` and `concurrent.futures` libraries. Designed for network diagnostics, security auditing, and identifying active services on a host.

## Features
- **Hostname Resolution:** Accepts both IPv4 addresses (e.g., `127.0.0.1`) and domain names.
- **Multi-Threaded Scanning:** Uses `ThreadPoolExecutor` to scan port ranges quickly without blocking.
- **Service Identification:** Automatically labels common open ports (HTTP, HTTPS, SSH, FTP, DNS, etc.).
- **Zero External Dependencies:** Runs using Python's built-in standard library.

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd python-port-scanner
   ```
2. Run the script using Python 3:
   ```bash
   python port_scanner.py
   ```
3. Enter your target IP/hostname and desired port range when prompted.

## Disclaimer
This tool is intended strictly for educational purposes and authorized network testing. Only scan networks and devices you own or have explicit permission to test.
