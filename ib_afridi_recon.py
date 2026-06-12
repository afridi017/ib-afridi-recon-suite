#!/usr/bin/env python3
# ============================================================
#   IB AFRIDI RECON SUITE
#   Ethical Hacking Toolkit - Made by IB Afridi
#   GitHub: @afridi017
#   !! Sirf apne network pe use karo !!
# ============================================================

import os
import sys
import socket
import subprocess
import datetime
import json
import threading
import time
import ipaddress

# --- Color codes (ANSI) ---
R  = "\033[91m"   # Red
G  = "\033[92m"   # Green
Y  = "\033[93m"   # Yellow
B  = "\033[94m"   # Blue
M  = "\033[95m"   # Magenta
C  = "\033[96m"   # Cyan
W  = "\033[97m"   # White
DIM = "\033[2m"
BOLD = "\033[1m"
RESET = "\033[0m"

# ─────────────────────────────────────────────
#  BANNER
# ─────────────────────────────────────────────
def print_banner():
    os.system("clear")
    banner = f"""
{R}{BOLD}
 ██╗██████╗      █████╗ ███████╗██████╗ ██╗██████╗ ██╗
 ██║██╔══██╗    ██╔══██╗██╔════╝██╔══██╗██║██╔══██╗██║
 ██║██████╔╝    ███████║█████╗  ██████╔╝██║██║  ██║██║
 ██║██╔══██╗    ██╔══██║██╔══╝  ██╔══██╗██║██║  ██║██║
 ██║██████╔╝    ██║  ██║██║     ██║  ██║██║██████╔╝██║
 ╚═╝╚═════╝     ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝╚═╝╚═════╝ ╚═╝
{RESET}{C}
        ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗
        ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║
        ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║
        ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║
        ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║
        ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝
{RESET}
{M}        ███████╗██╗   ██╗██╗████████╗███████╗{RESET}
{M}        ██╔════╝██║   ██║██║╚══██╔══╝██╔════╝{RESET}
{M}        ███████╗██║   ██║██║   ██║   █████╗  {RESET}
{M}        ╚════██║██║   ██║██║   ██║   ██╔══╝  {RESET}
{M}        ███████║╚██████╔╝██║   ██║   ███████╗{RESET}
{M}        ╚══════╝ ╚═════╝ ╚═╝   ╚═╝   ╚══════╝{RESET}

{Y}{'─'*60}{RESET}
{W}  {BOLD}Ethical Hacking Toolkit  |  Made by: IB Afridi{RESET}
{W}  GitHub: @afridi017  |  KPK, Pakistan 🇵🇰{RESET}
{DIM}  Only use on networks you own or have permission to test{RESET}
{Y}{'─'*60}{RESET}
"""
    print(banner)

# ─────────────────────────────────────────────
#  UTILITY: Save results to log
# ─────────────────────────────────────────────
LOG_FILE = "ib_afridi_scan_log.txt"

def save_log(tool_name, target, result):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"[{timestamp}] Tool: {tool_name} | Target: {target}\n")
        f.write(f"{'='*60}\n")
        f.write(result + "\n")
    print(f"\n{G}[✓] Nateeja save ho gaya: {LOG_FILE}{RESET}")

# ─────────────────────────────────────────────
#  LOADING ANIMATION
# ─────────────────────────────────────────────
def loading(msg="Scanning", seconds=2):
    chars = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
    end_time = time.time() + seconds
    i = 0
    while time.time() < end_time:
        print(f"\r{C}{chars[i % len(chars)]} {msg}...{RESET}", end="", flush=True)
        time.sleep(0.1)
        i += 1
    print("\r" + " " * 40 + "\r", end="")

# ─────────────────────────────────────────────
#  MODULE 1: IP INFO + GEO LOOKUP
# ─────────────────────────────────────────────
def ip_lookup():
    print(f"\n{B}{'─'*50}")
    print(f"  🌐  IP & Geo Lookup")
    print(f"{'─'*50}{RESET}")
    target = input(f"{Y}  Target IP ya domain daalo: {RESET}").strip()
    if not target:
        print(f"{R}  Kuch toh daalo bhai!{RESET}")
        return
    
    loading("IP info nikal raha hoon", 1)
    result_lines = []
    
    # Resolve IP
    try:
        ip = socket.gethostbyname(target)
        print(f"\n{G}  [✓] Resolved IP   : {W}{ip}{RESET}")
        result_lines.append(f"Resolved IP: {ip}")
    except Exception as e:
        print(f"{R}  [✗] Resolve nahi hua: {e}{RESET}")
        return

    # Hostname
    try:
        hostname = socket.gethostbyaddr(ip)[0]
        print(f"{G}  [✓] Hostname       : {W}{hostname}{RESET}")
        result_lines.append(f"Hostname: {hostname}")
    except:
        print(f"{DIM}  [!] Hostname nahi mila{RESET}")

    # Geo via curl (no API key needed)
    try:
        geo_raw = subprocess.check_output(
            ["curl", "-s", f"https://ipinfo.io/{ip}/json"],
            timeout=6
        ).decode()
        geo = json.loads(geo_raw)
        fields = ["city","region","country","org","timezone"]
        for f in fields:
            if f in geo:
                print(f"{G}  [✓] {f.capitalize():<12}: {W}{geo[f]}{RESET}")
                result_lines.append(f"{f}: {geo[f]}")
    except Exception as e:
        print(f"{DIM}  [!] Geo info nahi mili ({e}){RESET}")

    save_log("IP Lookup", target, "\n".join(result_lines))
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 2: PORT SCANNER (Custom - no nmap needed)
# ─────────────────────────────────────────────
open_ports = []

def scan_port(ip, port, timeout=0.5):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((ip, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"
            open_ports.append((port, service))
            print(f"  {G}[OPEN]{RESET}  Port {W}{port:<6}{RESET}  →  {C}{service}{RESET}")
        s.close()
    except:
        pass

def port_scanner():
    global open_ports
    open_ports = []
    print(f"\n{B}{'─'*50}")
    print(f"  🔍  Port Scanner")
    print(f"{'─'*50}{RESET}")
    target = input(f"{Y}  Target IP ya domain: {RESET}").strip()
    range_input = input(f"{Y}  Port range (e.g. 1-1000) [default: 1-1024]: {RESET}").strip()
    
    if not range_input:
        start_port, end_port = 1, 1024
    else:
        try:
            start_port, end_port = map(int, range_input.split("-"))
        except:
            print(f"{R}  Format galat hai bhai, use karo: 1-1000{RESET}")
            return
    
    try:
        ip = socket.gethostbyname(target)
    except:
        print(f"{R}  IP resolve nahi hua!{RESET}")
        return

    print(f"\n{C}  Scanning {ip} | Ports: {start_port}-{end_port}{RESET}")
    print(f"{Y}  {'─'*40}{RESET}")
    
    threads = []
    start_time = time.time()
    
    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(ip, port))
        t.start()
        threads.append(t)
        if len(threads) >= 200:  # batch size
            for th in threads:
                th.join()
            threads = []
    
    for th in threads:
        th.join()
    
    elapsed = round(time.time() - start_time, 2)
    
    if not open_ports:
        print(f"\n{R}  Koi open port nahi mila 😔{RESET}")
    else:
        print(f"\n{G}  {len(open_ports)} open ports mile! ⏱️ {elapsed}s{RESET}")
    
    result = f"Target: {ip}\nPorts Scanned: {start_port}-{end_port}\nOpen: {open_ports}"
    save_log("Port Scanner", target, result)
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 3: DNS ENUMERATION
# ─────────────────────────────────────────────
def dns_enum():
    print(f"\n{B}{'─'*50}")
    print(f"  📡  DNS Enumeration")
    print(f"{'─'*50}{RESET}")
    domain = input(f"{Y}  Domain daalo (e.g. example.com): {RESET}").strip()
    if not domain:
        return
    
    loading("DNS records nikal raha hoon", 1)
    record_types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]
    results = []
    
    print()
    for rtype in record_types:
        try:
            output = subprocess.check_output(
                ["dig", "+short", rtype, domain],
                timeout=5
            ).decode().strip()
            if output:
                print(f"  {G}[{rtype:<5}]{RESET} {W}{output}{RESET}")
                results.append(f"{rtype}: {output}")
            else:
                print(f"  {DIM}[{rtype:<5}] koi record nahi mila{RESET}")
        except FileNotFoundError:
            print(f"  {R}[!] 'dig' install nahi: sudo apt install dnsutils{RESET}")
            break
        except Exception as e:
            print(f"  {R}[{rtype}] Error: {e}{RESET}")
    
    save_log("DNS Enum", domain, "\n".join(results))
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 4: WHOIS LOOKUP
# ─────────────────────────────────────────────
def whois_lookup():
    print(f"\n{B}{'─'*50}")
    print(f"  📋  Whois Lookup")
    print(f"{'─'*50}{RESET}")
    target = input(f"{Y}  Domain ya IP daalo: {RESET}").strip()
    if not target:
        return
    
    loading("Whois query bhej raha hoon", 1)
    try:
        output = subprocess.check_output(
            ["whois", target], timeout=10
        ).decode()
        
        # Filter karo sirf important lines
        important_keys = ["Registrar","Creation","Expir","Updated","Name Server",
                          "Registrant","Country","Status","CIDR","NetRange","OrgName"]
        print()
        lines_saved = []
        for line in output.splitlines():
            for key in important_keys:
                if key.lower() in line.lower() and ":" in line:
                    print(f"  {G}{line.strip()}{RESET}")
                    lines_saved.append(line.strip())
                    break
        
        if not lines_saved:
            print(f"{DIM}{output[:500]}{RESET}")
        
        save_log("Whois", target, "\n".join(lines_saved))
    except FileNotFoundError:
        print(f"{R}  [!] whois install karo: sudo apt install whois{RESET}")
    except Exception as e:
        print(f"{R}  Error: {e}{RESET}")
    
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 5: BANNER GRABBING
# ─────────────────────────────────────────────
def banner_grab():
    print(f"\n{B}{'─'*50}")
    print(f"  🏷️   Banner Grabbing")
    print(f"{'─'*50}{RESET}")
    target = input(f"{Y}  Target IP ya domain: {RESET}").strip()
    port_input = input(f"{Y}  Port (default 80): {RESET}").strip()
    port = int(port_input) if port_input.isdigit() else 80
    
    loading("Banner grab kar raha hoon", 1)
    try:
        s = socket.socket()
        s.settimeout(5)
        s.connect((target, port))
        s.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = s.recv(1024).decode(errors="ignore")
        s.close()
        print(f"\n{G}  Banner mila:{RESET}")
        print(f"{W}{banner}{RESET}")
        save_log("Banner Grab", f"{target}:{port}", banner)
    except Exception as e:
        print(f"{R}  [✗] Banner nahi mila: {e}{RESET}")
    
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 6: SUBNET CALCULATOR
# ─────────────────────────────────────────────
def subnet_calc():
    print(f"\n{B}{'─'*50}")
    print(f"  🧮  Subnet Calculator")
    print(f"{'─'*50}{RESET}")
    cidr = input(f"{Y}  CIDR daalo (e.g. 192.168.1.0/24): {RESET}").strip()
    
    try:
        net = ipaddress.IPv4Network(cidr, strict=False)
        print(f"\n{G}  Network Address : {W}{net.network_address}{RESET}")
        print(f"{G}  Broadcast       : {W}{net.broadcast_address}{RESET}")
        print(f"{G}  Subnet Mask     : {W}{net.netmask}{RESET}")
        print(f"{G}  Total Hosts     : {W}{net.num_addresses}{RESET}")
        print(f"{G}  Usable Hosts    : {W}{net.num_addresses - 2}{RESET}")
        print(f"{G}  Prefix Length   : {W}/{net.prefixlen}{RESET}")
        
        if net.num_addresses <= 256:
            print(f"\n{C}  First 5 hosts:{RESET}")
            hosts = list(net.hosts())
            for h in hosts[:5]:
                print(f"    {W}{h}{RESET}")
            if len(hosts) > 5:
                print(f"    {DIM}... aur {len(hosts)-5} aur{RESET}")
    except Exception as e:
        print(f"{R}  [✗] Galat CIDR: {e}{RESET}")
    
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 7: MY INFO (System Info)
# ─────────────────────────────────────────────
def my_info():
    print(f"\n{B}{'─'*50}")
    print(f"  💻  Apna System Info")
    print(f"{'─'*50}{RESET}")
    loading("System check kar raha hoon", 1)
    
    # Local IP
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except:
        local_ip = "nahi mila"
    
    # Hostname
    hostname = socket.gethostname()
    
    # OS info
    try:
        uname = subprocess.check_output("uname -a", shell=True).decode().strip()
    except:
        uname = "N/A"
    
    # Network interfaces
    try:
        ifaces = subprocess.check_output("ip -brief addr", shell=True).decode().strip()
    except:
        ifaces = "N/A"
    
    # Public IP
    try:
        pub_ip = subprocess.check_output(
            ["curl", "-s", "https://api.ipify.org"], timeout=5
        ).decode().strip()
    except:
        pub_ip = "Internet nahi hai ya timeout"
    
    print(f"\n{G}  [✓] Hostname     : {W}{hostname}{RESET}")
    print(f"{G}  [✓] Local IP     : {W}{local_ip}{RESET}")
    print(f"{G}  [✓] Public IP    : {W}{pub_ip}{RESET}")
    print(f"{G}  [✓] OS Info      : {W}{uname}{RESET}")
    print(f"\n{C}  Network Interfaces:{RESET}")
    print(f"{W}{ifaces}{RESET}")
    
    input(f"\n{DIM}  Enter dabao menu par wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MODULE 8: VIEW LOGS
# ─────────────────────────────────────────────
def view_logs():
    print(f"\n{B}{'─'*50}")
    print(f"  📂  Scan Logs")
    print(f"{'─'*50}{RESET}")
    try:
        with open(LOG_FILE, "r") as f:
            content = f.read()
        if content.strip():
            print(f"{W}{content[-3000:]}{RESET}")  # last 3000 chars
        else:
            print(f"{DIM}  Abhi koi log nahi hai. Pehle koi scan karo!{RESET}")
    except FileNotFoundError:
        print(f"{DIM}  Log file nahi bani abhi tak.{RESET}")
    
    input(f"\n{DIM}  Enter dabao wapas jao...{RESET}")

# ─────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────
def menu():
    options = [
        ("1", "🌐  IP Info & Geo Lookup",     ip_lookup),
        ("2", "🔍  Port Scanner (Multi-thread)",port_scanner),
        ("3", "📡  DNS Enumeration",           dns_enum),
        ("4", "📋  Whois Lookup",              whois_lookup),
        ("5", "🏷️   Banner Grabbing",           banner_grab),
        ("6", "🧮  Subnet Calculator",         subnet_calc),
        ("7", "💻  My System Info",            my_info),
        ("8", "📂  View Scan Logs",            view_logs),
        ("0", "🚪  Exit",                      None),
    ]
    
    while True:
        print_banner()
        print(f"{Y}  ┌─ MODULES {'─'*38}┐{RESET}")
        for key, label, _ in options:
            color = R if key == "0" else G
            print(f"{Y}  │{RESET}  {color}[{key}]{RESET} {W}{label:<38}{RESET}{Y}│{RESET}")
        print(f"{Y}  └{'─'*48}┘{RESET}\n")
        
        choice = input(f"  {C}➤  Option choose karo: {RESET}").strip()
        
        matched = False
        for key, label, func in options:
            if choice == key:
                matched = True
                if func is None:
                    print(f"\n{M}  Allah Hafiz! IB Afridi Recon Suite se logout ho rahe ho 👋{RESET}\n")
                    sys.exit(0)
                func()
                break
        
        if not matched:
            print(f"{R}  Bhai, sahi option daalo!{RESET}")
            time.sleep(1)

# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print(f"\n\n{M}  Ctrl+C pakad liya! Allah Hafiz 👋{RESET}\n")
        sys.exit(0)
