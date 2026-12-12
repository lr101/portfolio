---
title: How a job search took Medion offline
description: Eight cores, 16 GB of RAM and a lesson in setting limits across containers.
topic: homelab
series: Machines
weight: 3
machine: Medion
ip: 10.217.236.12
host: nextcloud.medion.lr-projects.de
system: Laptop with 8 CPU cores and 16 GB of RAM
job: Files and media
---
Medion runs Nextcloud, Immich and Jellyfin. It also runs my hiring scraper. The scraper’s workers once consumed so much memory that the machine stopped responding. A background search could take down the photo library.

## Give the whole stack a budget

Individual worker limits helped, but the sum of those limits still exceeded what I wanted to give the scraper. The systemd slice now starts throttling at 4 GB and caps the group at 5 GB and three CPU cores.

On Medion, I install the slice from the scraper directory before bringing up the stack.

```sh
cd ~/homelab/medion/hiring_scraper
sudo install -m 0644 docker/hiring-scraper.slice /etc/systemd/system/
sudo systemctl daemon-reload
systemctl show hiring-scraper.slice -p MemoryHigh -p MemoryMax -p CPUQuotaPerSecUSec
```

If the limits are missing, check that systemd loaded the file. It can create an empty slice with the right name but no group limits.

I check [Grafana](https://grafana.medion.lr-projects.de/) during a run and open [Immich](https://immich.medion.lr-projects.de/) to see whether the other services still respond.

[Resource limits and worker settings](https://github.com/lr101/homelab/tree/main/medion/hiring_scraper#resource-limits)
