"""
Subnet Calculator — CCNA Study Tool
Calculates all subnet details from an IP address and prefix length or subnet mask.
"""
import ipaddress

def get_subnet_info(ip_input):
    try:
        network = ipaddress.IPv4Network(ip_input, strict=False)
    except ValueError as e:
        print(f"Error: {e}")
        return

    host_ip = ip_input.split('/')[0] if '/' in ip_input else ip_input.split()[0]

    print("\n" + "=" * 55)
    print(f"  SUBNET CALCULATOR RESULTS")
    print("=" * 55)
    print(f"  Input Address    : {host_ip}")
    print(f"  Network Address  : {network.network_address}")
    print(f"  Subnet Mask      : {network.netmask}")
    print(f"  Wildcard Mask    : {network.hostmask}")
    print(f"  Broadcast Addr   : {network.broadcast_address}")
    print(f"  Prefix Length    : /{network.prefixlen}")
    print(f"  Total Addresses  : {network.num_addresses:,}")
    print(f"  Usable Hosts     : {max(network.num_addresses - 2, 0):,}")

    # First and last usable hosts
    hosts = list(network.hosts())
    if hosts:
        print(f"  First Host       : {hosts[0]}")
        print(f"  Last Host        : {hosts[-1]}")
    else:
        print(f"  First Host       : N/A (no usable hosts)")
        print(f"  Last Host        : N/A")

    # IP Class
    first_octet = int(str(network.network_address).split('.')[0])
    if 1 <= first_octet <= 126:
        ip_class = "A"
    elif 128 <= first_octet <= 191:
        ip_class = "B"
    elif 192 <= first_octet <= 223:
        ip_class = "C"
    elif 224 <= first_octet <= 239:
        ip_class = "D (Multicast)"
    else:
        ip_class = "E (Reserved)"

    print(f"  IP Class         : Class {ip_class}")
    print(f"  Private Network  : {'Yes' if network.is_private else 'No'}")

    # Binary representation
    na = network.network_address
    print(f"\n  Binary Network   : {'.'.join(f'{int(o):08b}' for o in str(na).split('.'))}")
    print(f"  Binary Mask      : {'.'.join(f'{int(o):08b}' for o in str(network.netmask).split('.'))}")
    print("=" * 55)


def subnet_division(network_input, new_prefix):
    """Divide a network into subnets of a given prefix length."""
    try:
        network = ipaddress.IPv4Network(network_input, strict=True)
        subnets = list(network.subnets(new_prefix=new_prefix))
    except ValueError as e:
        print(f"Error: {e}")
        return

    print(f"\n  Dividing {network} into /{new_prefix} subnets")
    print(f"  Total subnets: {len(subnets)}")
    print(f"  Hosts per subnet: {subnets[0].num_addresses - 2 if subnets else 0}")
    print()
    print(f"  {'#':<5} {'Network':<20} {'First Host':<18} {'Last Host':<18} {'Broadcast'}")
    print("  " + "-" * 82)
    for i, sn in enumerate(subnets[:20], 1):  # Limit display to first 20
        hosts = list(sn.hosts())
        first = str(hosts[0]) if hosts else "N/A"
        last = str(hosts[-1]) if hosts else "N/A"
        print(f"  {i:<5} {str(sn):<20} {first:<18} {last:<18} {sn.broadcast_address}")
    if len(subnets) > 20:
        print(f"  ... and {len(subnets) - 20} more subnets")


def ip_in_network(ip, network_input):
    """Check if an IP belongs to a network."""
    try:
        ip_obj = ipaddress.IPv4Address(ip)
        net_obj = ipaddress.IPv4Network(network_input, strict=False)
        result = ip_obj in net_obj
        print(f"\n  {ip} is {'IN' if result else 'NOT IN'} network {net_obj}")
    except ValueError as e:
        print(f"Error: {e}")


def main():
    print("=" * 55)
    print("   SUBNET CALCULATOR — CCNA Study Tool")
    print("=" * 55)

    while True:
        print("\n1. Calculate Subnet Info (e.g. 192.168.1.0/24)")
        print("2. Divide Network into Subnets")
        print("3. Check if IP belongs to Network")
        print("4. Common Subnet Masks Reference")
        print("5. Exit")
        choice = input("\nChoose: ").strip()

        if choice == "1":
            ip = input("Enter IP/prefix (e.g. 192.168.10.50/26): ").strip()
            if ip:
                get_subnet_info(ip)

        elif choice == "2":
            network = input("Enter network (e.g. 10.0.0.0/8): ").strip()
            try:
                new_prefix = int(input("New prefix length (e.g. 24): ").strip())
                subnet_division(network, new_prefix)
            except ValueError:
                print("Invalid prefix.")

        elif choice == "3":
            ip = input("IP address to check: ").strip()
            network = input("Network (e.g. 192.168.1.0/24): ").strip()
            ip_in_network(ip, network)

        elif choice == "4":
            masks = [
                ("/8",  "255.0.0.0",       "16,777,214"),
                ("/16", "255.255.0.0",      "65,534"),
                ("/24", "255.255.255.0",    "254"),
                ("/25", "255.255.255.128",  "126"),
                ("/26", "255.255.255.192",  "62"),
                ("/27", "255.255.255.224",  "30"),
                ("/28", "255.255.255.240",  "14"),
                ("/29", "255.255.255.248",  "6"),
                ("/30", "255.255.255.252",  "2"),
            ]
            print(f"\n  {'Prefix':<8} {'Subnet Mask':<20} {'Usable Hosts'}")
            print("  " + "-" * 42)
            for p, m, h in masks:
                print(f"  {p:<8} {m:<20} {h}")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
