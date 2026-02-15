import os
import socket

# -------- Network scan --------
network = "10.0.2."

print("Scanning network 10.0.2.0/24\n")

alive_hosts = []

for i in range(1, 255):
    ip = network + str(i)
    response = os.system(f"ping -c 1 {ip} > /dev/null 2>&1")

    if response == 0:
        print(f"[+] Host is UP: {ip}")
        alive_hosts.append(ip)

# -------- Port scan --------
def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((ip, port))
    s.close()
    return result == 0

ports = [21, 22, 53, 80, 443]

for target in alive_hosts:
    print(f"\nScanning ports on {target}\n")
    for port in ports:
        if scan_port(target, port):
            print(f"[+] Port {port} OPEN")
