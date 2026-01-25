#!/bin/bash

# ==========================================
# Linux Server Hardening Script (L2 Level)
# Author: Mark Lukianov
# ==========================================

set -e

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

log_info() { echo -e "${GREEN}[INFO] $1${NC}"; }
log_error() { echo -e "${RED}[ERROR] $1${NC}"; }

# Check for Root privileges
if [[ $EUID -ne 0 ]]; then
   log_error "This script must be run as root (sudo)."
   exit 1
fi

log_info "Starting Linux Server Hardening..."

# 1. System Update
log_info "Updating package lists and upgrading system..."
apt-get update && apt-get upgrade -y

# 2. Install Essentials
log_info "Installing essential tools (curl, git, ufw, fail2ban, python3-pip)..."
apt-get install -y curl git ufw fail2ban python3-pip

# 3. Firewall Setup (UFW)
log_info "Configuring Firewall (UFW)..."
ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
# Enable without prompt
ufw --force enable

# 4. Fail2Ban Setup
log_info "Configuring Fail2Ban..."
# Create local config if not exists
if [ ! -f /etc/fail2ban/jail.local ]; then
    cp /etc/fail2ban/jail.conf /etc/fail2ban/jail.local
fi
systemctl restart fail2ban
systemctl enable fail2ban

log_info "Success! Server hardening complete."
