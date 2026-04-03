from scapy.all import ARP, Ether, srp

# Target subnet (adjust if needed later)

target_ip = "192.168.10.0/24"

# Create ARP request

arp = ARP(pdst=target_ip)
ether = Ether(dst="ff:ff:ff:ff:ff:ff")

packet = ether / arp

# Send and receive packets

result = srp(packet, timeout=2, verbose=0)[0]

# Print results

print("Active devices on network:\n")

for sent, received in result:
    print(f"IP: {received.psrc}  MAC: {received.hwsrc}")