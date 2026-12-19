---
title: WireGuard
description: Set up a WireGuard peer and check the tunnel, DNS and sign-in separately.
topic: homelab
series: Build
weight: 1
---
I use [Nextcloud](https://nextcloud.lr-projects.de/) from any browser. For the private dashboards, I connect to WireGuard first. A working tunnel gets me to the machine. I still need an account for the app.

## Add a device

On a new Linux VPS, the [WireGuard helper](https://github.com/lr101/homelab/blob/main/scripts/wireguard-cli.sh) offers a fresh server install under option 3. It enables forwarding and defaults to UDP port 51820. Allow that port at the provider firewall and use the VPS’s public endpoint for clients.

On the existing IONOS server, I run this from the repository root with administrator access.

```sh
sudo bash scripts/wireguard-cli.sh
```

1. Choose **1** to create a client on the existing interface. Check the proposed address against the peer list. Give each device its own profile.
2. Use the lab resolver, `10.217.236.1`, for private names. Check that the client routes `10.217.236.0/24` through the tunnel.
3. Import the profile into WireGuard on the device. Keep the file and QR code private. Both contain the client key.
4. Apply the server change with console access available. Restarting the interface can disconnect the session you’re using.

## Test one layer at a time

Activate the tunnel and open [Glance](https://home.thinkpad.lr-projects.de/). On Linux, check the following after sending traffic.

```sh
sudo wg show
getent ahostsv4 home.thinkpad.lr-projects.de
curl -I https://home.thinkpad.lr-projects.de/
```

A recent handshake confirms the peers exchanged traffic. The name should resolve to the ThinkPad at `10.217.236.3`. An HTTP response means the web route answered. A redirect to a sign-in page can be expected for protected services.

If DNS fails after a reboot, [check the host and Docker separately](../operations/).

## Lesson learned: Keep MTU low on fiber

When the tunnel connected and pings succeeded, HTTPS pages and SSH sessions still hung as soon as larger packets crossed the link. Our house’s optic fiber connection adds encapsulation overhead before traffic reaches the internet, and WireGuard adds its own UDP and encryption headers on top. Packets that exceed the real path MTU get dropped silently.

The helper script defaults to `MTU = 1400`. If a fiber or mobile link still stalls, lower `MTU` on both peers (for example `1360` or `1280`) and verify with an unfragmented ping from Linux:

```sh
ping -c 3 -M do -s 1352 10.217.236.1
```

Lower `-s` in steps of 20 until pings succeed, then set `MTU` to `(working -s value) + 28`.
