---
title: Keeping a second copy on Synology
description: How the laptops send snapshots to a separate storage device.
topic: homelab
series: Machines
weight: 6
machine: Synology
ip: 10.217.236.14
host: nas.lr-projects.de
system: Network storage running Synology DSM with SFTP and SSH keys
job: Backup storage
---
I can restore a local snapshot quickly. If the laptop’s disk fails, that snapshot may be gone too. Synology keeps another copy on separate hardware.

## Two ways in

I use the DSM web interface above to manage storage. The backup jobs use SFTP instead. The SSH alias `nas` points to a dedicated account with access to the matching repository folders.

From a configured laptop, I check the connection without uploading anything.

```sh
sftp nas
ls
bye
```

The ThinkPad plan targets `nas:/backup_thinkpad`. Medion uses `nas:/backup_medion`. A successful directory listing proves the account can connect. I still need a [test restore](../backups/) to confirm the repository can be read and decrypted.

[Synology account setup](https://github.com/lr101/homelab/blob/main/shared/backup/SETUP_SYNOLOGY.md) · [DSM certificate renewal](https://github.com/lr101/homelab/blob/main/synology/ACME_SETUP.md)
