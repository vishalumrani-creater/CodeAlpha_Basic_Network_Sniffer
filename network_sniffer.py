
from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

packet_count = 0


def analyze_packet(packet):
    global packet_count

    if IP in packet:
        packet_count += 1

        source = packet[IP].src
        destination = packet[IP].dst
        size = len(packet)

        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"
        else:
            protocol = "OTHER"

        print("\n" + "=" * 50)
        print("       BASIC NETWORK SNIFFER")
        print("=" * 50)

        print("Packet Number :", packet_count)
        print("Time          :", datetime.now())
        print("Source IP     :", source)
        print("Destination IP:", destination)
        print("Protocol      :", protocol)
        print("Packet Size   :", size, "bytes")

        print("=" * 50)


def start_sniffer():
    print("Basic Network Sniffer Started")
    print("Monitoring authorized network traffic...")
    print("Press CTRL + C to stop.\n")

    try:
        sniff(
            filter="ip",
            prn=analyze_packet,
            store=False
        )

    except KeyboardInterrupt:
        print("\nNetwork Sniffer Stopped.")
        print("Total packets analyzed:", packet_count)


if __name__ == "__main__":
    start_sniffer()
