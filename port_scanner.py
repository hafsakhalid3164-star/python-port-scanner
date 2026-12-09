import socket
import sys
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

# Common ports dictionary for quick service identification
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Proxy",
}


def scan_port(target_ip, port):
    """Attempts to connect to a specific TCP port on the target IP."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                service = COMMON_PORTS.get(port, "Unknown Service")
                print(f"[+] Port {port:<5} is OPEN  ({service})")
    except socket.error:
        pass


def main():
    print("-" * 50)
    print("        Simple Python TCP Port Scanner")
    print("-" * 50)

    target = input("Enter target IP address or hostname (e.g., 127.0.0.1): ").strip()

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("\n[!] Error: Hostname could not be resolved.")
        sys.exit()

    try:
        start_port = int(input("Enter start port (e.g., 1): "))
        end_port = int(input("Enter end port (e.g., 1024): "))
        if start_port < 1 or end_port > 65535 or start_port > end_port:
            raise ValueError
    except ValueError:
        print("\n[!] Error: Please enter valid port numbers between 1 and 65535.")
        sys.exit()

    print("-" * 50)
    print(f"Scanning Target : {target} ({target_ip})")
    print(f"Port Range      : {start_port} - {end_port}")
    print(f"Time Started    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    try:
        # Use ThreadPoolExecutor for faster concurrent scanning
        with ThreadPoolExecutor(max_workers=50) as executor:
            for port in range(start_port, end_port + 1):
                executor.submit(scan_port, target_ip, port)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user. Exiting...")
        sys.exit()

    print("-" * 50)
    print("Scan completed.")


if __name__ == "__main__":
    main()
