import argparse, ipaddress, json

def inspect(value):
    n = ipaddress.ip_network(value, strict=False)
    if n.version != 4:
        raise ValueError("IPv4 networks only")
    return {"network": str(n), "netmask": str(n.netmask), "broadcast": str(n.broadcast_address),
            "prefix": n.prefixlen, "total_addresses": n.num_addresses,
            "first_usable": str(n.network_address + 1) if n.num_addresses > 2 else None,
            "last_usable": str(n.broadcast_address - 1) if n.num_addresses > 2 else None}

def main():
    p = argparse.ArgumentParser(description="Inspect an IPv4 CIDR network.")
    p.add_argument("networks", nargs="*")
    p.add_argument("--json", action="store_true")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    if a.self_test:
        assert inspect("192.168.1.0/24")["total_addresses"] == 256
        print("self-test: OK")
        return
    if not a.networks:
        p.error("provide at least one IPv4 CIDR")
    for value in a.networks:
        try:
            result = inspect(value)
            print(json.dumps(result) if a.json else "\n".join(f"{k}: {v}" for k, v in result.items()))
        except ValueError as exc:
            p.error(f"{value}: {exc}")

if __name__ == "__main__":
    main()
