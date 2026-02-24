# Network Tools

A collection of Python network security tools for educational purposes.

 **Disclaimer** : These tools are for **educational and authorized testing only**. Only use them on networks and systems you own or have explicit permission to test. Unauthorized use is illegal.



## Project Structure
```
network-tools/
├── port_scanner/
│   └── port_scanner.py
├── web_scraper/
│   └── web_scraper.py
└── packet_sniffer/
    ├── packet_sniffer.py
    └── send_packet.py
```


## Requirements
```bash
pip install requests beautifulsoup4 urllib3
```

`socket` is built into Python — no install needed.



## Port Scanner

Scans the first 1024 ports of a target IP and lists which ones are open.

**Run:**
```bash
python port_scanner.py
```

**Change the target:**
```python
target_ip = "192.168.1.1"  # ← your target IP
```

**Example output:**
```
Port 22 is open
Port 80 is open
Port 443 is open
```


## Packet Sniffer

Two scripts that work together — one listens for raw packets, the other sends a test packet.

Requires **Administrator / root** privileges to run.

**Step 1 — Start the sniffer:**
```bash
python packet_sniffer.py
```

**Step 2 — Send a test packet (in a second terminal):**
```bash
python send_packet.py
```

**Change the target IP** in both files:
```python
# packet_sniffer.py
sniffer.bind(("YOUR_IP", 0))

# send_packet.py
sock.connect(("TARGET_IP", 135))
```


## Web Scraper

Extracts all links from a target webpage.

**Run:**
```bash
python web_scraper.py
```

**Change the target:**
```python
url = "https://example.com"  # ← your target URL
```

**Example output:**
```
https://iana.org/domains/example
https://example.com/about
https://example.com/contact

Total de liens trouvés: 3
```


## Legal Notice

These tools are provided for **learning purposes only**. The author is not responsible for any misuse. Always get **written permission** before scanning or sniffing any network you don't own.

