What is the likely IP address of the laptop for each trace?
- Likely Laptop IP Addresses
  - Capture-Speedtest-T1.pcap: 192.168.68.77
  - Capture-Speedtest-T2.pcap: 192.168.68.77
  - Capture-Speedtest-T3.pcap: 192.168.68.67
- Supporting Evidence and Wireshark Menu
  - Wireshark Menu: Statistics -> Conversations (IPv4 tab, sorted by Bytes/Packets)
  - Reasoning: A Speedtest moves hundreds of megabytes of data, whereas other local devices on the AP only generate a few kilobytes of background traffic. Sorting to find the most bytes or packet shows the ip of the device for the speedtest.
  - T1 (192.168.68.77): Transfers over 337 MB across its top four Speedtest flows
  - T2 (192.168.68.77): Transfers 336 MB in a single external flow (next largest local flow is 24 kB)
  - T3 (192.168.68.67): Transfers 246 MB across its top four Speedtest flows

Which of the two files do not use a VPN and which file uses a VPN?
- VPN vs. Non-VPN Identification
  - File Using a VPN: Capture-Speedtest-T2.pcap
  - Files Not Using a VPN: Capture-Speedtest-T1.pcap and Capture-Speedtest-T3.pcap
- Supporting Evidence (Encrypted vs. Visible Traffic)
  - Single Tunnel Endpoint vs. Multiple Servers: In T2, almost all Speedtest traffic flows between the laptop (192.168.68.77) and a single external IP address (187.14.235.45), whereas T1 and T3 open multiple direct parallel connections to four distinct Speedtest server IPs
  - Encrypted Tunnel vs. Visible Metadata: In T2, the laptop's traffic is encapsulated inside an encrypted UDP tunnel to the single VPN server, hiding the true destination IPs, DNS queries, and TLS Server Name Indication (SNI) hostnames; in T1 and T3, DNS queries, destination server IPs, and TLS handshake SNIs are directly visible on the local network

Are there any ARP packets present?
  - ARP Packets and Other Devices on the AP
  - ARP Presence: Yes, ARP packets are present across the traces (36 ARP packets in Capture-Speedtest-T3.pcap)
  - Three Non-Laptop Devices:
    - Device 1: MAC 74:fe:ce:3b:13:90 (TPLink) | IP: 192.168.68.1
    - Device 2: MAC 64:9a:63:a6:25:da (Ring) | IP: 192.168.68.58
    - Device 3: MAC 40:55:48:f3:79:1d (Quectel Wireless) | IP: 192.168.68.53

Can you identify the IP address of the router?
  - Router IP Address
  - Router IP: 192.168.68.1 (MAC: 74:fe:ce:3b:13:90)
  - Supporting Evidence (from Capture-Speedtest-T3.pcap)
    - Vendor OUI and Subnet Address: In ARP traffic, 192.168.68.1 resolves to the MAC prefix 74:fe:ce, which belongs to TP-Link (a router/access point manufacturer), and uses the standard .1 router address
    - Router Behavior: Multiple local devices send ARP requests asking about 192.168.68.1, and outbound Internet packets from the laptop are addressed at Layer 2 to 74:fe:ce:3b:13:90

Are there any DNS packets present?
  - DNS Presence: Yes, DNS packets are present in the non-VPN traces (106 DNS packets in Capture-Speedtest-T3.pcap)
  - Five Requested Host Names (from Capture-Speedtest-T3.pcap)
    - atm.common.mira.tm.svc.cloud.microsoft
    - slackb.com
    - init.itunes.apple.com
    - se2.itunes.apple.com
    - musicstatus.itunes.apple.com
  - Primary DNS Server and Relationship to the Router
    - Primary DNS Server: 206.225.75.225
    - Is it the AP / router? No, 206.225.75.225 is an external public/ISP DNS server rather than the local router (192.168.68.1). We know this because the IPv4 destination address of the DNS queries is 206.225.75.225 while the Layer 2 Ethernet destination MAC address is the TP-Link router (74:fe:ce:3b:13:90), showing that the laptop sends DNS queries directly to an external resolver routed through the local gateway

Identify which is 6 GHz, 2.4 GHz, VPN
  - Capture-Speedtest-T1.pcap: 6 GHz
  - Capture-Speedtest-T2.pcap: VPN
  - Capture-Speedtest-T3.pcap: 2.4 GHz
- Can you directly tell 6 GHz vs. 2.4 GHz from the trace? 
  - No, standard packet captures only record higher-level frames (like Ethernet) rather than physical-layer radio details, so the wireless frequency band is not directly visible in the trace
  - Expected Speed 6GHz vs 2.4 GHz: A 160 MHz 6 GHz link has much wider bandwidth and less interference than a 2.4 GHz link, resulting in significantly higher throughput.