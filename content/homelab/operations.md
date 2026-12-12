---
title: What I check when an app goes offline
description: Trace a failed request, diagnose DNS after a reboot and roll back a bad image.
topic: homelab
series: Operate
weight: 1
---
When Uptime Kuma reports an outage, I try a second app on the same machine. If both fail, I start with the network. If only one fails, I open its Compose directory.

## Check the service

```sh
cd ~/homelab/thinkpad/glance
docker compose ps -a
docker compose logs --since=15m --tail=100
docker stats --no-stream
df -h
```

A restart loop sends me to the first error in the logs. A full disk can stop a database from writing even when its container is running. I check the host graphs in [Grafana](https://grafana.medion.lr-projects.de/) around the time of the alert.

## The reboot that changed DNS

On Medion, the resolver configuration sometimes changed after a reboot. The VPN could be up while a container failed to resolve private names. I compare the same lookup on the host and in a new container.

```sh
getent ahostsv4 ha.thinkpad.lr-projects.de
docker run --rm busybox nslookup ha.thinkpad.lr-projects.de
```

Both should return `10.217.236.3`. If both fail, check WireGuard and the host resolver first. If only Docker fails, check its DNS configuration against [the Medion notes](https://github.com/lr101/homelab/blob/main/medion/README.md). A Docker daemon restart can interrupt every stack. I schedule that separately.

## Update one stack

Before pulling a new image, I record the running image ID and check the latest backup. For Glance I use the following sequence in its directory.

```sh
docker inspect --format '{{.Image}}' glance
docker compose pull glance
docker compose up -d glance
docker compose logs --tail=40 glance
```

I repeat the HTTP test from [the setup post](../setup/). If the release fails, I pin the previous image digest in Compose and recreate the service. For apps that migrate a database, I check the release’s downgrade instructions before changing versions.
