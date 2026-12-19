---
title: SMB Network Security
description: A segmented hybrid-cloud office network with VLANs, DMZ, IDS/IPS and RADIUS in Packet Tracer.
weight: 10
---
For a university network security assignment, I designed and configured a realistic small-to-medium business network operating in a hybrid-cloud environment inside Cisco Packet Tracer.

## Architecture and controls

The topology separates traffic across three security zones — **Internal**, **DMZ** and **External** — connecting multiple office departments, remote workers and cloud-hosted servers:

- **Segmentation**: every public-facing service sits in the DMZ, while internal departments live on separate VLANs restricted by inter-VLAN ACLs.
- **Resilience and remote access**: routers, firewalls, multilayer switches and fallback routes keep connectivity up, with a site-to-site VPN bridging the internal network to the cloud.
- **Detection and AAA**: IDS/IPS sensors watch for common attack patterns, and RADIUS enforces centralized authentication, authorization and accounting across network devices.
- **Device hardening**: unused switch ports are disabled, management access is restricted and spanning-tree guards protect the Layer 2 topology.

[Explore packet-tracer-org on GitHub](https://github.com/lr101/packet-tracer-org)
