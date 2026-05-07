import socket

common_ports = [21, 22, 23, 80, 443]

def scan_ports(ip):
    results = []

    for port in common_ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((ip, port))

        if result == 0:
            results.append(f"Port {port} is OPEN")
        else:
            results.append(f"Port {port} is CLOSED")

        s.close()

    return results