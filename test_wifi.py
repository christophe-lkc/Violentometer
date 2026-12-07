import subprocess
import sys

def scan_wifi(interface="wlan1"):
    print(f"Scanning for nearby Wi-Fi devices on interface '{interface}'...\n")
    
    try:
        # Run nmcli to get SSID (ID), BSSID (MAC address), and SIGNAL (power percentage)
        cmd = ["nmcli", "-f", "SSID,BSSID,SIGNAL", "device", "wifi", "list", "ifname", interface]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        # Display the output header and rows cleanly
        print(result.stdout)
        
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e.stderr}", file=sys.stderr)
        print("Tip: Make sure the interface name is correct and NetworkManager is running.", file=sys.stderr)
    except FileNotFoundError:
        print("Error: 'nmcli' tool not found. Ensure NetworkManager is installed.", file=sys.stderr)

if __name__ == "__main__":
    # Change 'wlan1' if your USB dongle uses a different interface name
    wifi_interface = "wlan0"
    scan_wifi(wifi_interface)
