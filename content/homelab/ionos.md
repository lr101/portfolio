---
title: One public address for a basement full of apps
description: How IONOS connects the private network and routes HTTPS requests.
topic: homelab
series: Machines
weight: 5
machine: IONOS
ip: 10.217.236.1
host: dns.ionos.lr-projects.de
system: Virtual private server running WireGuard, Traefik v3, AdGuard Home and CrowdSec
job: Public gateway
---
The VPS gives me a stable place for devices to meet. The private address above belongs to the tunnel. It’s also the address Medion uses for lab DNS. The access link opens AdGuard Home for authorised users.

## Two different jobs

WireGuard carries traffic between peers. Traefik accepts web traffic on ports 80 and 443 and forwards selected hostnames to services at home. The Traefik container has a configured ceiling of 0.4 CPU and 200 MB of RAM.

## Is the gateway the problem?

I compare the public Nextcloud link with the private Medion link over the VPN. If only the public route fails, I check the IONOS proxy logs and the hostname rule. If both fail, I check Medion before editing the gateway.

[Follow a Nextcloud request](../../posts/1-homelab-networking/) · [Gateway configuration](https://github.com/lr101/homelab/tree/main/ionos/traefik)
