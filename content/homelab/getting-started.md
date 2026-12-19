---
title: Getting started
description: Start here to connect to the VPN, set up your passkey, log into servers with SSH and find the right guide.
topic: homelab
series: Start
weight: 1
---
If you are new to the homelab, follow these steps in order. You do not need to read every page first. The first three steps get you into all apps; the rest show you how to open a server, set up SSH and make a safe change.

## 1. Turn on the VPN

Private apps stay off the public internet behind a **WireGuard** VPN (`10.217.236.0/24`).

1. Install the **WireGuard** app on your phone or laptop.
2. Import the client config file or scan the QR code from the homelab admin.
3. Switch the tunnel **On**.

If pages hang while the tunnel is connected, lower the client MTU (our fiber link needs extra overhead). See [WireGuard](../access/) for the full setup and MTU test.

## 2. Create your passkey login

Instead of memorizing separate passwords for every service, **Pocket ID** signs you in with a passkey (Face ID, Touch ID, Windows Hello or a security key).

1. Open your one-time Pocket ID invite link on the phone or computer you use most.
2. Save the passkey when prompted so it syncs across your devices.

See [Identity and TLS](../identity/) and the [SSO guide on GitHub](https://github.com/lr101/homelab/blob/main/docs/sso.md) for how group access works (such as `t3-code-papa` for Dad’s T3 Code).

## 3. Open the homepage and apps

Open [Glance](https://home.lr-projects.de/) (`https://home.lr-projects.de`) to see every public and private service with a live status indicator:

- **Photos:** `https://immich.medion.lr-projects.de`
- **Movies and TV:** `https://jellyfin.medion.lr-projects.de`
- **Smart home:** `https://ha.thinkpad.lr-projects.de`
- **Dad’s T3 Code:** `https://code-dad.dell.lr-projects.de`

Private URLs follow `<app>.<device>.lr-projects.de`, so `immich.medion.lr-projects.de` tells you the app runs on **Medion**. See the [Host inventory](../inventory/) to learn what each machine does.

## 4. Connect to a server (browser or SSH)

When you want to inspect logs, check disk space or restart a container, pick whichever option feels easier:

- **Browser (easiest):** Open Cockpit on Medion (`https://admin.medion.lr-projects.de`), Dell (`https://admin.dell.lr-projects.de`) or IONOS (`https://admin.ionos.lr-projects.de`), or DSM on the NAS (`https://nas.lr-projects.de`).
- **Terminal (SSH):** Create an `ed25519` key once (`ssh-keygen -t ed25519`), authorize your `.pub` key and save the five-host `~/.ssh/config` so `ssh medion` or `ssh thinkpad` works in two words.

Follow [Connect and SSH](../connecting/) for copy-pasteable commands, host IPs and `scp` examples.

## 5. Make your first safe change

Every service configuration lives in the [homelab Git repository](https://github.com/lr101/homelab) under `<device>/<service>/`. To restart a stuck app (for example Jellyfin on Medion):

```sh
ssh medion
cd ~/homelab_templates/medion/jellyfin
docker compose restart
```

To deploy a configuration change from Git, run `git pull` and `docker compose up -d` inside that service directory. Passwords stay in gitignored `.env` files on each host, and nightly encrypted backups run to the Synology NAS.

## Where to go next

| Goal | Guide |
| --- | --- |
| Set up SSH keys, `~/.ssh/config` or Cockpit | [Connect and SSH](../connecting/) |
| Add a WireGuard device or fix fiber MTU hangs | [WireGuard](../access/) |
| Understand which machine runs what | [Host inventory](../inventory/) |
| Deploy a Docker Compose stack | [Docker Compose](../setup/) |
| Check what broke or restart a failing stack | [Troubleshooting](../operations/) |
| Restore files or a database from backup | [Backups and recovery](../backups/) |
| Unblock a site or debug AdGuard Home DNS | [Docker and DNS](../docker-dns/) |
| Unban an IP blocked on Nextcloud | [CrowdSec](../crowdsec/) |
| Browse all plain-language guides and secret notes | [Docs on GitHub](https://github.com/lr101/homelab/tree/main/docs) |
