import tkinter as tk
from threading import Thread

from ping import check_ping
from portscanner import scan_ports
from scanner import get_device_info
from networkscan import scan_network


def run_scan():

    ip = ip_entry.get()

    output.delete(1.0, tk.END)

    output.insert(tk.END, check_ping(ip) + "\n\n")

    output.insert(tk.END, get_device_info(ip) + "\n")

    output.insert(tk.END, "\nPORT SCAN RESULTS:\n")

    ports = scan_ports(ip)

    for p in ports:
        output.insert(tk.END, p + "\n")


def threaded_network_scan():
    
    base_ip = network_entry.get()

    output.delete(1.0, tk.END)

    output.insert(tk.END, "Scanning network...\n\n")

    devices = scan_network(base_ip)

    output.insert(tk.END, "\nACTIVE DEVICES:\n\n")

    for d in devices:
        output.insert(tk.END, d + "\n")


def start_network_scan():
    
    Thread(target=threaded_network_scan).start()


root = tk.Tk()

root.title("Cyber Network Scanner By AryanX")

root.geometry("700x500")


tk.Label(root, text="Target IP").pack()

ip_entry = tk.Entry(root, width=30)

ip_entry.pack()


tk.Button(
    root,
    text="Scan Device",
    command=run_scan
).pack(pady=5)


tk.Label(
    root,
    text="Network Base IP (Example: 192.168.1)"
).pack()


network_entry = tk.Entry(root, width=30)

network_entry.pack()


tk.Button(
    root,
    text="Scan Network",
    command=start_network_scan
).pack(pady=5)


output = tk.Text(root, width=80, height=25)

output.pack(pady=10)


root.mainloop()