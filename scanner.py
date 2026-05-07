import socket

def get_device_info(ip):
    try:
        hostname = socket.gethostbyaddr(ip)[0]

        return f"""
IP Address : {ip}
Hostname   : {hostname}
"""
    except:
        return "Device information not found"