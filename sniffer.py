from scapy.all import sniff, IP, IPv6, TCP, UDP, ICMP, ARP, Raw
import threading
from datetime import datetime

class PacketSniffer:
    def __init__(self, max_packets=100):
        self.max_packets = max_packets
        self.packets = []
        self.running = False
        self.thread = None

    def _analyze(self, packet):
        timestamp = datetime.now().strftime("%H:%M:%S")
        src = dst = "-"
        protocol = "OTHER"
        payload = ""

        if packet.haslayer(IP):
            src = packet[IP].src
            dst = packet[IP].dst
        elif packet.haslayer(IPv6):
            src = packet[IPv6].src
            dst = packet[IPv6].dst
        elif packet.haslayer(ARP):
            src = packet[ARP].psrc
            dst = packet[ARP].pdst

        if packet.haslayer(TCP):
            protocol = f"TCP/{packet[TCP].dport}"
        elif packet.haslayer(UDP):
            protocol = f"UDP/{packet[UDP].dport}"
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
        elif packet.haslayer(ARP):
            protocol = "ARP"

        if packet.haslayer(Raw):
            raw = bytes(packet[Raw].load)
            payload = raw[:120].decode("utf-8", errors="replace")
            if not payload.strip():
                payload = raw[:60].hex(" ")

        record = {
            "time": timestamp,
            "source": src,
            "destination": dst,
            "protocol": protocol,
            "length": len(packet),
            "payload": payload
        }

        self.packets.append(record)
        if len(self.packets) > self.max_packets:
            self.packets.pop(0)

    def _capture(self):
        try:
            sniff(
                filter="ip or ip6 or arp",
                prn=self._analyze,
                store=False,
                stop_filter=lambda _: not self.running
            )
        except Exception as exc:
            self.packets.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "source": "-",
                "destination": "-",
                "protocol": "ERROR",
                "length": 0,
                "payload": str(exc)
            })
        finally:
            self.running = False

    def start(self):
        if self.running:
            return {"status": "info", "message": "Capture is already running"}

        self.running = True
        self.thread = threading.Thread(target=self._capture, daemon=True)
        self.thread.start()
        return {"status": "success", "message": "Packet capture started"}

    def stop(self):
        self.running = False
        return {"status": "success", "message": "Packet capture stopped"}

    def clear(self):
        self.packets.clear()

    def get_packets(self):
        return list(reversed(self.packets))
