---
title: Connect and SSH
description: Reach each homelab machine in the browser with Cockpit or DSM, or set up SSH keys and host shortcuts.
topic: homelab
series: Start
weight: 2
---
Before connecting to any private machine, switch **WireGuard** on (see [WireGuard](../access/)) or join the home network. You can manage most hosts in a web browser without installing extra tools, or connect from a terminal with SSH.

## Quick reference

| Device | WireGuard IP | Browser admin | SSH shortcut |
| --- | --- | --- | --- |
| IONOS | `10.217.236.1` | `admin.ionos.lr-projects.de` (Cockpit) | `ssh ionos` |
| ThinkPad | `10.217.236.3` | SSH only | `ssh thinkpad` |
| Medion | `10.217.236.12` | `admin.medion.lr-projects.de` (Cockpit) | `ssh medion` |
| Synology NAS | `10.217.236.18` | `nas.lr-projects.de` (DSM) | `ssh nas` |
| Dell | `10.217.236.22` | `admin.dell.lr-projects.de` (Cockpit) | `ssh dell` |

## Connect in the browser

Medion, Dell and IONOS run **Cockpit**, which provides CPU and disk graphs, systemd logs, safe reboots and an in-browser terminal.

1. Connect to WireGuard and open `https://admin.medion.lr-projects.de` (or `.dell` / `.ionos`).
2. Approve the **Pocket ID** passkey prompt.
3. Sign in with the host’s Linux username and password.

For the Synology NAS, open `https://nas.lr-projects.de` and sign in to DSM for **File Station** and **Storage Manager**.

## Set up SSH (one-time)

SSH works out of the box in Linux, macOS Terminal and Windows PowerShell.

1. Generate an `ed25519` key pair on your computer:

```sh
ssh-keygen -t ed25519 -C "my-laptop"
```

2. Keep `~/.ssh/id_ed25519` private. Copy `~/.ssh/id_ed25519.pub` to each Linux host (or send the `.pub` text to the homelab admin):

```sh
ssh-copy-id <user>@10.217.236.12
```

For Synology, follow the [Synology SSH key setup](https://github.com/lr101/homelab/blob/main/shared/backup/SETUP_SYNOLOGY.md) so directory permissions match DSM’s strict checks.

3. Add host shortcuts to `~/.ssh/config` so you never have to remember IP addresses:

```sshconfig
Host ionos
    HostName 10.217.236.1
    User <user>
    IdentityFile ~/.ssh/id_ed25519

Host thinkpad
    HostName 10.217.236.3
    User <user>
    IdentityFile ~/.ssh/id_ed25519

Host medion
    HostName 10.217.236.12
    User <user>
    IdentityFile ~/.ssh/id_ed25519

Host nas
    HostName 10.217.236.18
    User <nas-user>
    IdentityFile ~/.ssh/id_ed25519

Host dell
    HostName 10.217.236.22
    User <user>
    IdentityFile ~/.ssh/id_ed25519
```

4. On Linux or macOS, restrict file permissions and test the connection:

```sh
chmod 600 ~/.ssh/config
ssh medion
docker ps
```

## Copy files with `scp`

Once `~/.ssh/config` is in place, `scp` uses the same shortcuts:

```sh
scp notes.txt medion:~/notes.txt
scp thinkpad:~/homelab_templates/shared/backup/logs/backup.log .
```

## First checks if a connection fails

- **`Operation timed out`:** Confirm WireGuard is active and test `ping 10.217.236.1`.
- **`Permission denied (publickey)`:** Check `IdentityFile` in `~/.ssh/config` and confirm your `.pub` key is in `~/.ssh/authorized_keys` on the server.
- **Session connects, then freezes on output:** Lower the WireGuard `MTU` for fiber overhead (see [WireGuard](../access/)).
