import subprocess
import time

# List of services to monitor
# sshd is usually always present, and ufw (your firewall) is great for testing
SERVICES_TO_MONITOR = ['ssh', 'ufw'] 

def check_service_status(service_name):
    """Checks if the service is running (returns True if active)"""
    try:
        # systemctl is-active returns 'active\n' if everything is ok
        result = subprocess.run(
            ['systemctl', 'is-active', service_name],
            capture_output=True,
            text=True,
            check=False # Do not raise an exception if the status is not active
        )
        status = result.stdout.strip()
        return status == 'active'
    except Exception as e:
        print(f"[ERROR] Error checking status for {service_name}: {e}")
        return False

def restart_service(service_name):
    """Attempts to restart a failed service"""
    print(f"[HEALER] Attempting to restart service {service_name}...")
    try:
        subprocess.run(
            ['systemctl', 'restart', service_name],
            check=True
        )
        print(f"[OK] Service {service_name} restarted successfully!")
        return True
    except subprocess.CalledProcessError:
        print(f"[FAIL] Failed to restart {service_name}. Manual intervention required!")
        return False

def main():
    print(f"[*] Starting Auto-Healer. Monitoring: {', '.join(SERVICES_TO_MONITOR)}")
    
    # Infinite monitoring loop (every 10 seconds)
    while True:
        for service in SERVICES_TO_MONITOR:
            is_active = check_service_status(service)
            
            if not is_active:
                print(f"[!] WARNING: Service {service} is down or stopped!")
                # Attempting to heal
                success = restart_service(service)
                if not success:
                    # Here we can add Telegram alerts in the future
                    pass
        
        # Wait 10 seconds before the next check
        time.sleep(10)

if __name__ == '__main__':
    # Root privileges are required to manage services via systemctl
    print("IMPORTANT: Run this script using sudo!")
    main()