# Coding Project 2

This directory contains our scapy script (`script.py`) and answers for Coding Project 2 for CSE 30264 - Computer Networks in Fall 2026.

| **Name** | **NetID** |
|---|---|
| Brandon Martinez | bmarti32 |
| Bae Reh | breh |

## Files

| **File** | **Description** |
|---|---|
| `README-Wireshark.md` | Answers for the Wireshark exploration |
| `README-scapy.md` | Answers for the scapy section |
| `script.py` | Reports flag and option statistics for one flow in the non-VPN traces |
| `requirements.txt` | Python dependencies (scapy) |

## Setup

From the `cp2` directory:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running

`script.py` takes in four parameters: the source IP, the source port, the destination IP, and the destination port. It reports the results for each of the two non-VPN traces (T1 and T3) separately.

```
python3 script.py 192.168.68.77 59615 199.27.249.234 8080
```

## Caveats

* The pcap files are not included in the repository. Download them from Canvas and place them in the `cp2` directory.

## Credits

  * This `README.md` was written with Claude (Anthropic) for markdown formatting.
