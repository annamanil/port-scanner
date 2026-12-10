import socket
import threading
from queue import Queue
from datetime import datetime
import argparse

print_lock = threading.Lock()
results = {}

def grab_banner(sock):
    try:
        sock.settimeout(1)
        banner = sock.recv(1024).decode(errors="ignore").strip()
        return banner if banner else "No banner"
    except:
        return "No banner"

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            banner = grab_banner(sock)
            with print_lock:
                print(f"Port {port}: OPEN  |  Banner: {banner}")
                results[port] = banner
        sock.close()
    except socket.error:
        pass

def worker(target, q):
    while not q.empty():
        port = q.get()
        scan_port(target, port)
        q.task_done()

def main():
    parser = argparse.ArgumentParser(description="Multithreaded Port Scanner with Banner Grabbing")
    parser.add_argument("target", help="Target IP address")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Number of threads")
    args = parser.parse_args()

    print(f"Scanning {args.target} ports {args.start}-{args.end} with {args.threads} threads")
    print(f"Started: {datetime.now()}\n")

    q = Queue()
    for port in range(args.start, args.end + 1):
        q.put(port)

    threads = []
    for _ in range(args.threads):
        t = threading.Thread(target=worker, args=(args.target, q))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print(f"\nFinished: {datetime.now()}")
    print(f"\nSummary — {len(results)} open ports found:")
    for port, banner in sorted(results.items()):
        print(f"  {port}: {banner}")

if __name__ == "__main__":
    main()