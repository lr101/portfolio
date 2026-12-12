---
title: Bringing up the first Compose stack
description: Run Glance on a new Linux host, test it locally and connect it to Traefik.
topic: homelab
series: Build
weight: 3
---
I start with Glance because it needs only a configuration directory and static assets. If the dashboard won’t load, there’s no database or background worker to investigate.

## Prepare a fresh host

Install Git, Docker Engine and the Compose plugin. Use a Linux account that can run Docker. The commands below assume a new checkout and a working Docker daemon.

```sh
git clone https://github.com/lr101/homelab.git
cd homelab/thinkpad/glance
docker compose version
docker network inspect frontend >/dev/null 2>&1 || docker network create frontend
docker compose config --quiet
```

Compose expects an existing network called `frontend`. Traefik uses it to reach several stacks. I keep each app in its own directory so I can update one service without restarting its neighbours.

## Check the dashboard before adding DNS

```sh
docker compose up -d
docker compose ps
docker compose logs --tail=40 glance
docker run --rm --network frontend curlimages/curl -fsS -o /dev/null http://glance:8080/
```

The last command starts a temporary client on the same network. A successful exit confirms that Glance serves a page. Port 8080 stays inside Docker.

## Connect the proxy

On the ThinkPad, [the proxy stack](https://github.com/lr101/homelab/tree/main/thinkpad/traefik) also expects an external network named `influxdb-network`. Create it if missing. Supply the certificate provider credentials in the proxy’s local environment and check the configured domains before starting it.

```sh
cd ../traefik
docker network inspect influxdb-network >/dev/null 2>&1 || docker network create influxdb-network
docker compose config --quiet
docker compose up -d
docker compose logs --tail=40 reverse-proxy
```

Point the private dashboard name at the host’s WireGuard address. The name must match the Glance router rule and the certificate. If you’re adapting the stack, replace my domain and the links in `glance/config/home.yml` with your own.

[Glance configuration on GitHub](https://github.com/lr101/homelab/tree/main/thinkpad/glance)
