# Network Packet Analyzer

A beginner-friendly Python + Scapy project that captures network packets and displays useful packet information through a local HTML/CSS dashboard.

## Features

- Capture packets with Scapy.
- Display source and destination IP addresses.
- Identify TCP, UDP, ICMP and ARP traffic.
- Show packet length.
- Preview Raw payload data when present.
- Start, stop and clear capture from a browser.
- Local Flask dashboard with responsive HTML/CSS.
- Keeps the latest 100 packets in memory.

## Project Structure

```text
network_packet_analyzer/
├── app.py
├── sniffer.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Requirements

- Windows 10/11, Linux or macOS
- Python 3.10+
- Npcap on Windows
- Administrator/root privileges may be required for packet capture
- Flask
- Scapy

## Windows Installation

1. Install Python and make sure `python --version` works.
2. Install Npcap from the official Nmap/Npcap website.
3. Open Command Prompt or PowerShell in this project folder.
4. Create a virtual environment:

```powershell
python -m venv venv
```

5. Activate it:

```powershell
venv\Scripts\activate
```

6. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

Start the web application:

```powershell
python app.py
```

Open the displayed local address in your browser:

```text
http://127.0.0.1:5000
```

Click **Start Capture** and generate normal traffic by visiting websites or running permitted network commands on your own machine.

## Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
sudo python app.py
```

## How It Works

1. `app.py` starts the Flask web server.
2. `sniffer.py` creates a Scapy packet-capture thread.
3. Scapy receives packets from the local network interface.
4. The analyzer extracts IP addresses, protocol information, packet size and a limited Raw payload preview.
5. Flask exposes the captured records through `/api/packets`.
6. `index.html` requests packet data every 1.5 seconds.
7. `style.css` provides the dashboard layout and responsive design.

## Protocol Basics

### IP
Internet Protocol provides addressing and routing information. A packet normally contains a source IP and destination IP.

### TCP
Transmission Control Protocol is connection-oriented and provides reliable, ordered delivery. Common examples include web traffic and many application protocols.

### UDP
User Datagram Protocol is connectionless and has lower overhead. It is common in DNS, streaming, voice/video and other latency-sensitive applications.

### ICMP
Internet Control Message Protocol is used for network control and diagnostic messages. `ping` is a common example.

### ARP
Address Resolution Protocol helps a local IPv4 network discover the MAC address associated with an IPv4 address.

## Packet Structure

A packet can be viewed as layers:

```text
Ethernet
   └── IP / IPv6
        └── TCP / UDP / ICMP
             └── Application data / Raw payload
```

The exact layers depend on the packet.

## Security and Privacy

Use this project only on networks and devices you own or have explicit permission to monitor. Do not attempt to capture credentials, private communications or other people's traffic. Payload previews are intentionally limited and are not intended to reconstruct communications.

## Troubleshooting

### "No libpcap provider available"
On Windows, install Npcap and restart the terminal. If capture still fails, run the terminal with appropriate administrative privileges.

### No packets appear
Generate traffic on the same machine, check that Npcap is installed correctly, and verify that the selected interface can see traffic.

### Permission error
Run the application with the privileges required by your operating system for packet capture.

## Learning Outcomes

After completing this project, you should understand:

- What a network packet is.
- How source and destination addresses work.
- The difference between TCP, UDP, ICMP and ARP.
- How packet capture tools observe traffic.
- How Python can process packet metadata.
- How a Flask backend can provide data to an HTML/CSS/JavaScript dashboard.

## Suggested Future Improvements

- Add network-interface selection.
- Add protocol filtering.
- Add packet-detail modal.
- Export captured metadata to CSV/JSON.
- Add charts for protocol distribution.
- Add authentication if deployed beyond localhost.
