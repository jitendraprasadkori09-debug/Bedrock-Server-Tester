# Bedrock Server Tester

A small Python command-line tool that checks whether a Minecraft Bedrock server (including a Geyser Bedrock endpoint) responds to a Bedrock status ping.

## What it checks

- Whether the Bedrock server responds to a status ping
- The version string reported by the server
- Online player count and maximum player count
- Server MOTD and ping latency, when available

> **Important:** A successful ping does not prove that a player can join. It does not test account authentication, whitelist access, gameplay, or full Java/Bedrock compatibility.

## Requirements

- Python 3.9 or newer
- Network access to the server's Bedrock address and UDP port

## Setup

1. Install Python from [python.org](https://www.python.org/downloads/) if it is not already installed.
2. Open Command Prompt in this project folder.
3. Install the dependency:

   ```bash
   py -m pip install -r requirements.txt
   ```

## Run

You can enter the server address and port when prompted:

```bash
py bedrock_tester.py
```

Or provide them as arguments:

```bash
py bedrock_tester.py play.example.net 19132
```

For an Aternos server, use the Bedrock address and the Bedrock UDP port shown by your server/provider. Do not assume the Java port is also the Bedrock port.

## Troubleshooting

- Make sure the server is online while testing.
- Check that Geyser is installed and enabled if testing a Java server for Bedrock players.
- Confirm the Bedrock UDP port in the server/provider panel.
- A timeout can mean the server is offline, the port is wrong, or the network/provider is not allowing the UDP ping.

## License

MIT
