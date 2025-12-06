import random
import ipaddress

# --------------------------------------
# Random MAC
# --------------------------------------
def random_mac():
    """Return a random MAC address (unicast, globally unique)."""
    mac = [random.randint(0x00, 0xFF) for _ in range(6)]
    mac[0] &= 0xFC  # Ensure unicast + globally unique
    return ":".join(f"{b:02x}" for b in mac)


def random_mac_multicast():
    """Return a random multicast MAC address."""
    mac = [random.randint(0x00, 0xFF) for _ in range(6)]
    mac[0] |= 0x01  # Set multicast bit
    return ":".join(f"{b:02x}" for b in mac)


# --------------------------------------
# Random IPv4
# --------------------------------------
def random_ipv4(private=False):
    """Return a random IPv4 address; optionally private."""
    if private:
        # Choose a private range
        private_ranges = [
            ipaddress.IPv4Network("10.0.0.0/8"),
            ipaddress.IPv4Network("172.16.0.0/12"),
            ipaddress.IPv4Network("192.168.0.0/16"),
        ]
        net = random.choice(private_ranges)
        return str(random.choice(list(net.hosts())))
    
    # Full IPv4 range
    return ".".join(str(random.randint(0, 255)) for _ in range(4))


# --------------------------------------
# Random IPv6
# --------------------------------------
def random_ipv6(global_addr=False, unique_local=False):
    """Return a random IPv6 address."""
    if global_addr:
        # Global unicast: 2000::/3
        prefix = int("001", 2) << 125
        rand_bits = random.getrandbits(125)
        val = prefix | rand_bits
        return str(ipaddress.IPv6Address(val))
    
    if unique_local:
        # Unique Local: fc00::/7
        prefix = int("1111110", 2) << 121
        rand_bits = random.getrandbits(121)
        val = prefix | rand_bits
        return str(ipaddress.IPv6Address(val))
    
    # Full IPv6 range (random)
    return str(ipaddress.IPv6Address(random.getrandbits(128)))


# --------------------------------------
# Convenience shortcuts
# --------------------------------------
def ipv4():
    return random_ipv4()

def ipv4_private():
    return random_ipv4(private=True)

def ipv6():
    return random_ipv6()

def ipv6_global():
    return random_ipv6(global_addr=True)

def ipv6_unique():
    return random_ipv6(unique_local=True)

def mac():
    return random_mac()

def mac_multicast():
    return random_mac_multicast()
