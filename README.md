# 🔍 Custom Multithreaded Port Scanner

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-red?logo=kalilinux&logoColor=white)
![Speedup](https://img.shields.io/badge/Speedup-54x-orange)

A Python-based TCP port scanner with multithreading for speed and banner grabbing for service identification — built to understand socket programming and concurrency fundamentals behind tools like Nmap.

## 🎯 Features
- ⚡ Multithreaded scanning (configurable thread count via CLI)
- 🔍 Banner grabbing for service version detection
- 🎨 Color-coded terminal output
- 🖥️ CLI interface built with argparse

## 📊 Performance
Tested against Metasploitable2 (1000 ports):

| Version | Time |
|---|---|
| 🐢 Single-threaded | 30.42s |
| 🚀 Multithreaded (100 threads) | 0.56s |

**~54x speedup** demonstrating the practical benefit of concurrent I/O for network scanning.

## 🚀 Usage
```bash
python3 src/scanner_threaded.py <target_ip> -s <start_port> -e <end_port> -t <threads>
```

### With banner grabbing
```bash
python3 src/scanner_banner.py <target_ip> -s <start_port> -e <end_port> -t <threads>
```

## 💻 Example
```bash
python3 src/scanner_banner.py 192.168.56.129 -s 1 -e 1000 -t 100
```

## ⚠️ Known Limitations
- Banner grabbing only works for protocols that send data immediately on connect (FTP, SSH). Protocols requiring a client request first (HTTP, SMTP) show "No banner" — would require protocol-specific probes to fix.

## 🧪 Tested Against
Metasploitable2 VM (isolated lab environment)