import ipaddress
import re
import subprocess
import sys
import urllib.error
import urllib.request
import typer


app = typer.Typer(no_args_is_help=True)


def get_mac(ip: str) -> str | None:
    try:
        subprocess.run(
            ["ping", "-n", "-c", "1", "-W", "1", ip],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        with open("/proc/net/arp") as f:
            for line in f:
                parts = line.split()
                if parts[0] == ip and parts[3] != "00:00:00:00:00:00":
                    return parts[3]
    except Exception:
        return None
    return None


def get_vendor(mac: str) -> str | None:
    normalized_mac = mac.replace("-", ":").strip()
    url = f"https://api.macvendors.com/{normalized_mac}"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "py-tooling-net/1.0"},
    )

    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            vendor = response.read().decode("utf-8").strip()
            return vendor if vendor else None
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
        return None


@app.command()
def scan(netmask: str = typer.Argument(..., help="Netmask to scan (e.g. 192.168.1.0/24)")):
    """Scan the network for active IP addresses using the provided netmask."""
    typer.echo(f"Scanning network: {netmask}...")

    try:
        network = ipaddress.ip_network(netmask, strict=False)
    except ValueError as e:
        typer.echo(f"Error: Invalid netmask '{netmask}': {e}", err=True)
        raise typer.Exit(code=1)

    try:
        for ip in network.hosts():
            ip_str = str(ip)

            try:
                result = subprocess.run(
                    ["ping", "-n", "-c", "1", "-W", "1", ip_str],
                    capture_output=True,
                    text=True,
                    timeout=3,
                    check=False,
                )
            except subprocess.TimeoutExpired:
                continue

            if result.returncode == 0:
                typer.echo(ip_str)

    except KeyboardInterrupt:
        typer.echo("\nScan interrupted by user. Exiting...")
        raise typer.Exit(code=0)


@app.command()
def mac(ip: str | None = typer.Argument(None, help="IP address to look up MAC for")):
    """Look up the MAC address for a given IP address."""
    ips = sys.stdin.read().splitlines() if ip is None else [ip]

    for addr in ips:
        addr = addr.strip()
        if not addr:
            continue

        mac_addr = get_mac(addr)

        if mac_addr:
            typer.echo(mac_addr)
        else:
            typer.secho(f"Could not find MAC for {addr}", fg=typer.colors.RED, err=True)


@app.command()
def ispi(mac_addr: str | None = typer.Argument(None, help="MAC address to check")):
    """Check whether a MAC address belongs to a Raspberry Pi."""
    macs = sys.stdin.read().splitlines() if mac_addr is None else [mac_addr]

    for m in macs:
        m = m.strip()
        if not m:
            continue

        try:
            vendor = get_vendor(m)
        except Exception as e:
            typer.secho(f"Vendor lookup failed for {m}: {e}", fg=typer.colors.RED, err=True)
            continue

        if vendor is None:
            typer.secho(f"Vendor lookup failed for {m}", fg=typer.colors.RED, err=True)
            continue

        if "raspberry pi" in vendor.lower():
            typer.secho(f"Yes, {m} is a Raspberry Pi address.", fg=typer.colors.GREEN)
        else:
            typer.secho(
                f"No, {m} is not a known Raspberry Pi address. Vendor: {vendor}",
                fg=typer.colors.RED,
            )


if __name__ == "__main__":
    app()
