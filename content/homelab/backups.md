---
title: Backups and recovery
description: How the laptops share backup code and restore data from Synology.
topic: homelab
weight: 4
---
A fresh checkout can recreate the Immich containers. It can’t bring back a single photograph. The distinction between configuration and data shapes how I back up the lab.

## One job, different plans

ThinkPad and Medion use the same Autorestic container. Each host supplies its own plan in `.autorestic.yml`. A location selects the files to capture and a backend specifies where the snapshots go. This lets me change the list of directories on one laptop without maintaining another copy of the backup service.

## Getting snapshots off the laptop

Synology provides a separate storage destination over SFTP. The backup container mounts SSH credentials read-only. The first connection establishes the NAS host key. Later runs use that recorded identity. Autorestic sends backup metrics to InfluxDB, so I can check the history separately from the service uptime checks.

## Recovering a directory

First I look through snapshot metadata for the correct host, path and time. I restore into a separate directory and check the files and their ownership before replacing anything. For an application with a database, the database and application files need to describe the same point in time.

[Backup plans and restore commands](https://github.com/lr101/homelab/tree/main/shared/backup) · [Synology setup](https://github.com/lr101/homelab/blob/main/shared/backup/SETUP_SYNOLOGY.md)
