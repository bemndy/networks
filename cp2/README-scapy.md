# CP2 - scapy

The script reports stats for a single direction of one flow, given the source IP, source port, destination IP, and destination port. It reads the two non-VPN pcaps and reports each one separately. For each trace we picked the client (laptop) to server flow with the most packets, found by counting TCP packets per 4-tuple with the laptop as the source.

## Capture-Speedtest-T1.pcap

- python3 script.py 192.168.68.77 59615 199.27.249.234 8080

```bash
Packets matched: 20608
Flow: 192.168.68.77:59615 -> 199.27.249.234:8080 (laptop to Speedtest server)
Packets with SYN flag: 1
Packets with RST flag: 1
Packets with FIN flag: 1
Packets with IP options: 0
Packets with TCP options: 20607
TCP options length: mean 12.00 bytes, median 12 bytes
```

## Capture-Speedtest-T3.pcap

- python3 script.py 192.168.68.67 58481 199.27.249.234 8080
```bash
Flow: 192.168.68.67:58481 -> 199.27.249.234:8080 (laptop to Speedtest server)
Packets matched: 20486
Packets with SYN flag: 1
Packets with RST flag: 1
Packets with FIN flag: 1
Packets with IP options: 0
Packets with TCP options: 20485
TCP options length: mean 12.00 bytes, median 12 bytes
```
## Notes

- The SYN, RST, and FIN counts are per connection, so really only one just shows up
- TCP Data offset or Header Length (4 bits): Indicates the length of the TCP header in 32-bit words (minimum 5 words or 20 Bytes, maximum 15 words or 60 Bytes). This directly affects the overall header size. (https://www.noction.com/blog/tcp-header)
