---
title: A separate desktop for development
description: Why T3 Code and browser previews run on a Dell OptiPlex 5090.
topic: homelab
series: Machines
weight: 4
machine: Dell
ip: 10.217.236.19
host: code.dell.lr-projects.de
system: Dell OptiPlex 5090, Intel Core i3-10105 at 3.70 GHz, 4 cores, 16 GB RAM
job: Development
---
A build can consume a lot of CPU for a few minutes. I put those bursts on the Dell so they don’t compete with the databases on the laptops.

## Opening a workspace

I connect to WireGuard, open T3 Code and sign in through Pocket ID. The main instance mounts its workspace at `/workspace`. Traefik handles the development preview hostnames. A second T3 Code stack has its own persistent directories.

## After a container update

The main container has an 8 GB memory limit and 1 GB of shared memory for Chromium. If startup fails, I check the logs for a directory the runtime user can’t write to.

```sh
cd ~/homelab/dell/t3-code
docker compose ps
docker compose logs --tail=60
```

Before changing ownership, I stop the affected service and back up the persistent directories. The [migration notes](https://github.com/lr101/homelab/tree/main/dell/t3-code) cover the paths that need to be writable by UID 1000.
