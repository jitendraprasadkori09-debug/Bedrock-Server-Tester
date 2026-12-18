#!/usr/bin/env python3
"""Check whether a Minecraft Bedrock server responds to a status ping."""

import argparse
import sys

from mcstatus import BedrockServer


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check a Minecraft Bedrock server status endpoint."
    )
    parser.add_argument("address", nargs="?", help="Server hostname or IP address")
    parser.add_argument(
        "port", nargs="?", type=int, help="Bedrock UDP port (often 19132)"
    )
    args = parser.parse_args()

    address = args.address or input("Enter Bedrock server address: ").strip()
    if not address:
        print("[ERROR] Server address cannot be empty.")
        return 2

    if args.port is not None:
        port = args.port
    else:
        raw_port = input("Enter Bedrock UDP port [19132]: ").strip()
        try:
            port = int(raw_port) if raw_port else 19132
        except ValueError:
            print("[ERROR] Port must be a number.")
            return 2

    if not 1 <= port <= 65535:
        print("[ERROR] Port must be between 1 and 65535.")
        return 2

    print(f"\nChecking {address}:{port} ...")
    try:
        server = BedrockServer.lookup(f"{address}:{port}", timeout=5)
        status = server.status()
        print("\n[ONLINE] The Bedrock endpoint responded to a status ping.")
        print(f"Version: {status.version.name}")
        print(f"Players: {status.players.online}/{status.players.max}")
        print(f"MOTD: {status.motd}")
        print(f"Latency: {status.latency:.1f} ms")
        print("\nNote: This checks server status only; it does not test joining.")
        return 0
    except Exception as error:
        print("\n[FAILED] No Bedrock status response was received.")
        print(f"Reason: {error}")
        print("Check that the server is online and that the Bedrock UDP port is correct.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
