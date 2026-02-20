import time
import re
import subprocess
from collections import defaultdict

# CONFIGURATION
LOG_FILE = '/var/log/auth.log'
MAX_RETRIES = 3  # How many failed attempts before a ban

# Regex to find "Failed password" and extract the IP
FAILED_LOGIN_PATTERN = re.compile(r"Failed password .* from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})")

# Dictionary to store failed attempts: {IP: count}
ip_attempts = defaultdict(int)

def follow_log(file_path):
    """Generator that reads new lines from a file (like tail -f)"""
    try:
        with open(file_path, 'r') as file:
            file.seek(0, 2) # Go to the end of the file
            while True:
                line = file.readline()
                if not line:
                    time.sleep(0.5)
                    continue
                yield line
    except FileNotFoundError:
        print(f"[ERROR] File {file_path} not found.")
        exit(1)

def ban_ip(ip_address):
    """Bans the IP address using iptables"""
    print(f"[!!!] BANNING IP: {ip_address} (Exceeded max retries)")
    
    # Constructing the firewall command
    # -A INPUT: append to incoming traffic rules
    # -s IP: source IP
    # -j DROP: drop the connection
    command = ["iptables", "-I", "INPUT", "1", "-s", ip_address, "-j", "DROP"]
    
    try:
        # Run the command at the system level
        subprocess.run(command, check=True)
        print(f"[OK] IP {ip_address} successfully blocked in firewall.")
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] Could not ban IP. Missing sudo privileges? Error: {e}")
    except FileNotFoundError:
        print("[FAIL] 'iptables' command not found. Is the firewall installed?")

def main():
    print(f"[*] Starting Watcher. Hunting for bad actors in: {LOG_FILE}")
    print(f"[*] Max allowed failures: {MAX_RETRIES}")
    
    # Read the log in real-time
    for line in follow_log(LOG_FILE):
        match = FAILED_LOGIN_PATTERN.search(line)
        if match:
            attacker_ip = match.group(1)
            
            # Increment the counter for this specific IP
            ip_attempts[attacker_ip] += 1
            count = ip_attempts[attacker_ip]
            
            print(f"[!] Failed login from {attacker_ip}. Attempt {count}/{MAX_RETRIES}")
            
            # If attempts reach the limit — BAN
            if count >= MAX_RETRIES:
                ban_ip(attacker_ip)
                # Reset the counter so we don't try to ban an already banned IP
                del ip_attempts[attacker_ip]

if __name__ == '__main__':
    # Script requires root privileges for iptables and log reading
    main()