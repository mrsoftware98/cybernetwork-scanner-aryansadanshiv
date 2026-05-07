from ping3 import ping

def check_ping(ip):
    response = ping(ip)

    if response:
        return f"{ip} is ONLINE"
    else:
        return f"{ip} is OFFLINE"