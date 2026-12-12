---
aliases: ["/projects/2-homelab/"]
weight: 1
topic: homelab
series: Machines
title: Host inventory
description: The private address book and the trade-offs behind each host.
---
I split the lab by what can fail together. A long build on Dell shouldn’t interrupt Home Assistant. Losing a laptop shouldn’t take its backup with it.

## Private address book

Connect to [WireGuard](../../homelab/access/) first. These are private addresses from lab DNS. Use the linked service names for HTTPS. Traefik uses the name to select a route.

| Machine | WireGuard IP | Primary job |
| --- | --- | --- |
{{% machines %}}

## Why two laptops?

The ThinkPad runs the dashboard, home automation and sensors. Medion runs the larger storage and search workloads. The split helps when I restart one host, but both still rely on the same home connection.

[Browse the service inventory](https://github.com/lr101/homelab#applications) for the full list of stacks, update policies and backup coverage.
