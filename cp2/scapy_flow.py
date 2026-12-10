#!/usr/bin/env python3

import argparse
import os
import statistics
from scapy.all import PcapReader, IP, TCP, UDP

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["Capture-Speedtest-T1.pcap", "Capture-Speedtest-T3.pcap"]

def parse_args():
    parser = argparse.ArgumentParser(description="Count TCP flags and options for one flow in the non-VPN traces")
    parser.add_argument("source_ip", type=str, help="IP address of the source host")
    parser.add_argument("source_port", type=int, help="Port number of the source host")
    parser.add_argument("dest_ip", type=str, help="IP address of the destination host")
    parser.add_argument("dest_port", type=int, help="Port number of the destination host")
    return parser.parse_args()

def get_endpoints(packet):
    '''Return (src_ip, src_port, dst_ip, dst_port) for an IP TCP/UDP packet, else None.'''
    if IP not in packet:
        return None
    if TCP in packet:
        l4 = packet[TCP]
    elif UDP in packet:
        l4 = packet[UDP]
    else:
        return None
    return packet[IP].src, l4.sport, packet[IP].dst, l4.dport

def is_match(packet, source_ip, source_port, dest_ip, dest_port):
    '''True if the packet goes from source_ip:source_port to dest_ip:dest_port.'''
    endpoints = get_endpoints(packet)
    if endpoints is None:
        return False
    return endpoints == (source_ip, source_port, dest_ip, dest_port)

def find_matches(reader, args):
    '''Return a list of the packets in the reader that match the requested flow.'''
    matches = []
    for p in reader:
        if is_match(p, args.source_ip, args.source_port, args.dest_ip, args.dest_port):
            matches.append(p)
    return matches

def report(file, matches, args):
    '''Print the flag and option statistics for the matched packets of one file.'''
    syn, rst, fin, ip_opts = 0, 0, 0, 0
    tcp_opt_lens = []
    for p in matches:
        # IP header with options is > than 20 bytes
        if p[IP].ihl > 5:
            ip_opts += 1
        if TCP not in p:
            continue
        flags = p[TCP].flags
        if flags.S: syn += 1
        if flags.R: rst += 1
        if flags.F: fin += 1
        # same with TCP header 
        opt_len = p[TCP].dataofs * 4 - 20
        if opt_len > 0:
            tcp_opt_lens.append(opt_len)

    print(f"File: {file}")
    print(f"Flow: {args.source_ip}:{args.source_port} -> {args.dest_ip}:{args.dest_port}")
    print(f"Packets matched: {len(matches)}")
    print(f"Packets with SYN flag: {syn}")
    print(f"Packets with RST flag: {rst}")
    print(f"Packets with FIN flag: {fin}")
    print(f"Packets with IP options: {ip_opts}")
    print(f"Packets with TCP options: {len(tcp_opt_lens)}")
    if tcp_opt_lens:
        print(f"TCP options length (bytes): mean {statistics.mean(tcp_opt_lens):.2f}, "
              f"median {statistics.median(tcp_opt_lens)}")
    else:
        print("TCP options length (bytes): no TCP options present")

def main():
    args = parse_args()
    for index, file in enumerate(FILES):
        with PcapReader(os.path.join(HERE, file)) as reader:
            matches = find_matches(reader, args)
        if index > 0:
            print()
        report(file, matches, args)

if __name__ == "__main__":
    main()
