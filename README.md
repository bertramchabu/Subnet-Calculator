# Subnet Calculator — CCNA Study Tool

A Python subnet calculator for CCNA exam preparation. Computes all subnet details from an IP address and prefix/mask.

## Features

- Full subnet info: network address, broadcast, first/last host, mask, wildcard
- Binary representation of network and mask
- IP class detection (A, B, C, D, E)
- Private vs public network detection
- Divide a network into equal subnets (VLSM prep)
- Check if an IP belongs to a specific network
- Common subnet mask reference table

## Tech Stack

- Python 3
- `ipaddress` module (standard library)

## How to Run

```bash
python subnet_calculator.py
```

## Example

```
Input: 192.168.10.50/26

Network Address  : 192.168.10.0
Subnet Mask      : 255.255.255.192
Wildcard Mask    : 0.0.63
Broadcast Addr   : 192.168.10.63
Prefix Length    : /26
Usable Hosts     : 62
First Host       : 192.168.10.1
Last Host        : 192.168.10.62
IP Class         : Class C
Private Network  : Yes
```

## CCNA Topics Covered

- IPv4 addressing and subnetting
- Network/broadcast address identification
- Wildcard masks (used in ACLs and OSPF)
- VLSM (Variable Length Subnet Masking)

## What I Learned

- Python `ipaddress` module
- Bitwise subnet math
- VLSM and subnetting logic
