---
title: The ThinkPad that runs the house
description: Why Home Assistant, the temperature service and Glance share a laptop.
topic: homelab
series: Machines
weight: 2
machine: ThinkPad
ip: 10.217.236.3
host: home.thinkpad.lr-projects.de
system: Laptop running Docker Compose, Traefik v3 and Home Assistant with MariaDB
job: Home automation
---
I want the temperature history and home controls to stay available while Medion indexes photos. That’s why Home Assistant and TempServer live here. The ThinkPad also runs the Stick-It backend and its geographic database.

## From the dashboard to a sensor

I open Glance using the link above, then [Home Assistant](https://ha.thinkpad.lr-projects.de/). Glance listens on port 8080 inside Docker. Traefik accepts HTTPS on 443. The dashboard has a one-CPU limit and a 512 MB memory limit.

## Rebuilding the configuration

Home Assistant references local values with `!secret`. After a fresh checkout, restore `thinkpad/ha/config/secrets.yaml` before starting the stack. The recorder needs its MariaDB connection string to save history. I check the history view as well as the dashboard after a restart.

[ThinkPad stacks](https://github.com/lr101/homelab/tree/main/thinkpad) · [Deploy Glance](../setup/)
