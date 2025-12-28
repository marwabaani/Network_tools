import socket

def scan_ports(ip):
    for port in range(1, 1025):
        sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip,port))
        if result == 0:
            print(f"Port {port} is open")
        sock.close()
target_ip="192.168.1.0" # change it to the addr ip you want to scan
scan_ports(target_ip)