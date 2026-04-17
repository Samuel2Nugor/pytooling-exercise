import typer
import sys
import socket
import subprocess
import ipaddress

app = typer.Typer(no_args_is_help=True)

@app.command()
def scan(netmask: str = typer.Argument(..., help="Netmask to scan (e.g., 192.168.1.0/24)")):
    """Scan the network for active IP addresses using the provided netmask."""
    print(f"Scanning network: {netmask}...")
    
    try:
        network = ipaddress.ip_network(netmask, strict=False)
    except ValueError as e:
        print(f"Error: Invalid netmask '{netmask}'. {e}")
        raise typer.Exit(code=1)

    # Simple ping sweep for the entire network
    # Note: On MacOS, -t 1 is 1 second timeout. -c 1 is 1 packet.
    # We scan all addresses in the network including network and broadcast
    # because the user might want to scan a specific IP or a very small range.
    try:
        for ip in network:
            ip_str = str(ip)
            # Using ping -c 1 -t 1 ip
            try:
                result = subprocess.run(
                    ["ping", "-n", "-c", "1", "-W", "1", ip_str],
                    capture_output=True,
                    text=True,
                    timeout=3,
                )
                if result.returncode == 0:
                    print(ip_str)
                else:
                    error_msg = result.stderr.strip()
                    output = f"{ip_str} (error: {error_msg})" if error_msg else ip_str
                    typer.secho(output, fg=typer.colors.RED, err=True)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                raise
    except KeyboardInterrupt:
        print("\nScan interrupted by user. Exiting...")
        raise typer.Exit(code=0)

@app.command()
def mac(ip: str | None = typer.Argument(None, help="IP address to look up MAC for")):
    """Look up the MAC address for a given IP adress."""
    ips = sys.stdin.read().split() if ip is None else [ip]
    for addr in ips:
        addr = addr.strip()
        if not addr:
            continue
        mac_addr = _get_mac(addr)
        if mac_addr:
            typer.echo(mac_addr)
        else:
            typer.secho(f"Could not find MAC for {addr}", fg=typer.colors.RED, err=True)

@app.command()
def ispi(
        mac_addr: str | None = typer.Argument(None, help="MAc address to check"),
        ip: str | None = typer.Argument(None, help="IP adress (optional, used in output message only)"),):

    """Check whether a MAC address belongs to a Raspberry Pi """
    macs = sys.stdin.read().splitlines() if mac_addr is None else [mac_addr]
    for m in macs:
        m = m.strip()
        if not m:
            continue
        try:
            vendor = _get_vendor(m)
        except Exception as e:
            typer.secho(f"Vendor lookup failed for {m}: {e}", fg=typer.colors.RED, err=True)
            continue

        is_pi = vendor is not None and "raspberry pi" in vendor.lower()
        subject = f"{m} {ip}" if ip else m

        if is_pi:
            typer.secho(f"Yes, {subject} is a Raspberry pi adddres.", fg=typer.colors.GREEN)
        else:
            typer.secho(f"No, {subject} is not a known Raspberry Pi address.", fg=typer.colors.RED)


if __name__ == "__main__":
    app()
