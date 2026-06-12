#!/bin/bash
# ============================================================
#   IB AFRIDI RECON SUITE - Auto Installer
#   Made by IB Afridi | @afridi017
# ============================================================

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
RESET='\033[0m'

echo ""
echo -e "${CYAN}╔══════════════════════════════════════════╗${RESET}"
echo -e "${CYAN}║   IB AFRIDI RECON SUITE - Installer      ║${RESET}"
echo -e "${CYAN}║   Made by: IB Afridi @afridi017     ║${RESET}"
echo -e "${CYAN}╚══════════════════════════════════════════╝${RESET}"
echo ""

# Check Python3
echo -e "${YELLOW}[*] Python3 check kar raha hoon...${RESET}"
if ! command -v python3 &>/dev/null; then
    echo -e "${RED}[✗] Python3 nahi mila! Install ho raha hai...${RESET}"
    sudo apt install python3 -y
else
    echo -e "${GREEN}[✓] Python3 already installed hai${RESET}"
fi

# Update apt
echo -e "${YELLOW}[*] Package list update ho rahi hai...${RESET}"
sudo apt update -qq

# Install system tools
TOOLS=("curl" "whois" "dnsutils")
for tool in "${TOOLS[@]}"; do
    echo -e "${YELLOW}[*] ${tool} check kar raha hoon...${RESET}"
    if ! command -v $tool &>/dev/null; then
        sudo apt install $tool -y -qq
        echo -e "${GREEN}[✓] ${tool} install ho gaya!${RESET}"
    else
        echo -e "${GREEN}[✓] ${tool} already hai${RESET}"
    fi
done

# Give execute permission
chmod +x ib_afridi_recon.py
echo -e "${GREEN}[✓] Permission set ho gaya${RESET}"

echo ""
echo -e "${GREEN}╔══════════════════════════════════════════╗${RESET}"
echo -e "${GREEN}║   Installation Complete! ✅               ║${RESET}"
echo -e "${GREEN}║   Run: python3 ib_afridi_recon.py        ║${RESET}"
echo -e "${GREEN}╚══════════════════════════════════════════╝${RESET}"
echo ""

# Auto launch option
read -p "$(echo -e ${CYAN}"Abhi run karein? (y/n): "${RESET})" choice
if [[ "$choice" == "y" || "$choice" == "Y" ]]; then
    python3 ib_afridi_recon.py
fi
