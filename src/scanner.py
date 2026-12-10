import socket
import sys
from datetime import datetime

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.error:
        return False

def main():
    target = input("Enter target IP: ")
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))

    print(f"\nScanning {target} from port {start_port} to {end_port}")
    print(f"Started at: {datetime.now()}\n")

    open_ports = []
    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            print(f"Port {port}: OPEN")
            open_ports.append(port)

    print(f"\nScan complete. Open ports: {open_ports}")

if __name__ == "__main__":
    main()