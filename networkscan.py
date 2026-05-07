import subprocess
import platform

def ping_device(ip):
    
    param = "-n" if platform.system().lower() == "windows" else "-c"

    command = ["ping", param, "1", ip]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0


def scan_network(base_ip):

    active_devices = []

    for i in range(1, 50):

        ip = f"{base_ip}.{i}"

        if ping_device(ip):
            active_devices.append(ip)

    return active_devices