<div align="center">

```
██╗██████╗      █████╗ ███████╗██████╗ ██╗██████╗ ██╗
██║██╔══██╗    ██╔══██╗██╔════╝██╔══██╗██║██╔══██╗██║
██║██████╔╝    ███████║█████╗  ██████╔╝██║██║  ██║██║
██║██╔══██╗    ██╔══██║██╔══╝  ██╔══██╗██║██║  ██║██║
██║██████╔╝    ██║  ██║██║     ██║  ██║██║██████╔╝██║
╚═╝╚═════╝     ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝╚═╝╚═════╝ ╚═╝
     RECON SUITE — Ethical Hacking Toolkit
```

**A powerful, terminal-based ethical hacking & reconnaissance toolkit**  
**Built with ❤️ by [IB Afridi](https://github.com/afridi017) from KPK, Pakistan 🇵🇰**

---

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-black?style=for-the-badge&logo=linux&logoColor=white)](https://kali.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Author](https://img.shields.io/badge/Author-IB%20Afridi-red?style=for-the-badge&logo=github)](https://github.com/afridi017)
[![Stars](https://img.shields.io/github/stars/afridi017/ib-afridi-recon-suite?style=for-the-badge&color=yellow)](https://github.com/afridi017/ib-afridi-recon-suite/stargazers)
[![Ethical](https://img.shields.io/badge/Use%20Ethically-Only%20on%20authorized%20systems-orange?style=for-the-badge)](https://github.com/afridi017)

</div>

---

## 📸 Preview

```
╔══════════════════════════════════════════════════════════════╗
║  IB AFRIDI RECON SUITE  |  Ethical Hacking Toolkit           ║
║  GitHub: @afridi017  |  KPK, Pakistan 🇵🇰               ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  ┌─ MODULES ──────────────────────────────────────────┐     ║
║  │  [1] 🌐  IP Info & Geo Lookup                       │     ║
║  │  [2] 🔍  Port Scanner (Multi-thread)                │     ║
║  │  [3] 📡  DNS Enumeration                            │     ║
║  │  [4] 📋  Whois Lookup                               │     ║
║  │  [5] 🏷️   Banner Grabbing                           │     ║
║  │  [6] 🧮  Subnet Calculator                          │     ║
║  │  [7] 💻  My System Info                             │     ║
║  │  [8] 📂  View Scan Logs                             │     ║
║  │  [0] 🚪  Exit                                       │     ║
║  └────────────────────────────────────────────────────┘     ║
╚══════════════════════════════════════════════════════════════╝
```

---

## ✨ Features

| Module | Description |
|--------|-------------|
| 🌐 **IP & Geo Lookup** | Resolve any domain/IP and get city, country, org, timezone |
| 🔍 **Port Scanner** | Multi-threaded fast port scan with service detection |
| 📡 **DNS Enumeration** | A, AAAA, MX, NS, TXT, CNAME, SOA record lookup |
| 📋 **Whois Lookup** | Domain ownership, registrar, expiry info |
| 🏷️ **Banner Grabbing** | Grab server banners to identify services |
| 🧮 **Subnet Calculator** | CIDR breakdown — netmask, hosts, broadcast |
| 💻 **System Info** | Your local IP, public IP, network interfaces, OS details |
| 📂 **Scan Logs** | Auto-saves all scan results with timestamps to a log file |

---

## ⚙️ Requirements

- **OS:** Kali Linux (recommended) / Any Debian-based Linux
- **Python:** 3.8 or higher
- **Tools:** `curl`, `whois`, `dig` (dnsutils)

---

## 🚀 Installation

### Method 1 — Git Clone (Recommended)

```bash
# Step 1: Clone the repo
git clone https://github.com/afridi017/ib-afridi-recon-suite.git

# Step 2: Go into the folder
cd ib-afridi-recon-suite

# Step 3: Install system dependencies
sudo apt update && sudo apt install curl whois dnsutils -y

# Step 4: Install Python dependencies
pip3 install -r requirements.txt

# Step 5: Give execute permission
chmod +x ib_afridi_recon.py

# Step 6: Run it!
python3 ib_afridi_recon.py
```

### Method 2 — One-Line Quick Install

```bash
git clone https://github.com/afridi017/ib-afridi-recon-suite.git && cd ib-afridi-recon-suite && sudo apt install curl whois dnsutils -y && python3 ib_afridi_recon.py
```

---

## 📋 Usage Guide

```bash
# Basic run
python3 ib_afridi_recon.py

# If you get permission error
chmod +x ib_afridi_recon.py
./ib_afridi_recon.py
```

### Example: IP Geo Lookup
```
➤  Option choose karo: 1
   Target IP ya domain daalo: google.com

   [✓] Resolved IP   : 142.250.185.46
   [✓] Hostname       : lga25s80-in-f14.1e100.net
   [✓] City           : Mountain View
   [✓] Country        : US
   [✓] Org            : AS15169 Google LLC
```

### Example: Port Scan
```
➤  Option choose karo: 2
   Target IP ya domain: 192.168.1.1
   Port range (e.g. 1-1000): 1-500

   [OPEN]  Port 22      →  ssh
   [OPEN]  Port 80      →  http
   [OPEN]  Port 443     →  https

   3 open ports mile! ⏱️ 2.31s
```

### Example: DNS Enum
```
➤  Option choose karo: 3
   Domain daalo: example.com

   [A    ] 93.184.216.34
   [MX   ] 0 .
   [NS   ] a.iana-servers.net. b.iana-servers.net.
   [TXT  ] "v=spf1 -all"
```

---

## 📁 Project Structure

```
ib-afridi-recon-suite/
│
├── 📄 ib_afridi_recon.py     ← Main script (run this!)
├── 📄 requirements.txt        ← Python dependencies
├── 📄 install.sh              ← Auto-install script
├── 📄 README.md               ← You are here
├── 📄 LICENSE                 ← MIT License
│
└── 📁 .github/
    └── 📁 ISSUE_TEMPLATE/
        ├── bug_report.md
        └── feature_request.md
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `dig: command not found` | `sudo apt install dnsutils` |
| `whois: command not found` | `sudo apt install whois` |
| `curl: command not found` | `sudo apt install curl` |
| Permission denied | `chmod +x ib_afridi_recon.py` |
| Python not found | `sudo apt install python3` |
| Slow port scan | Reduce port range (e.g. `1-500`) |

---

## ⚠️ Legal Disclaimer

> **This tool is made for educational purposes and authorized penetration testing ONLY.**  
> Do NOT use this tool against systems you do not own or have explicit permission to test.  
> The author (IB Afridi) is not responsible for any misuse or illegal activity.  
> Always follow your country's cybersecurity laws and ethical hacking guidelines.

---

## 👨‍💻 About the Author

<div align="center">

**IB Afridi**  
Independent Developer & Ethical Hacker  
📍 Khyber Pakhtunkhwa, Pakistan 🇵🇰

[![GitHub](https://img.shields.io/badge/GitHub-@afridi017-black?style=flat-square&logo=github)](https://github.com/afridi017)
[![Website](https://img.shields.io/badge/Website-ib--afridi.netlify.app-blue?style=flat-square&logo=netlify)](https://ib-afridi.netlify.app)

</div>

---

## ⭐ Support

Agar yeh tool acha laga toh **Star ⭐ zaroor do** — isse IB Afridi ko motivation milta hai aur aur tools banata hai!

```
🌟 Star  →  Motivation milti hai
🍴 Fork  →  Khud improvements karo
🐛 Issue →  Bug report karo
💬 PR    →  Contribution karo
```

---

<div align="center">

**Made with ❤️ by IB Afridi | KPK, Pakistan 🇵🇰**  
*"Ethical hacking is not a crime, it's a skill."*

</div>
