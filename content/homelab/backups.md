---
title: A backup is only useful if I can restore it
description: Configure Autorestic, follow the Nextcloud backup and restore Glance to a scratch directory.
topic: homelab
series: Operate
weight: 2
---
Git gives me the Compose files. It can’t bring back yesterday’s photos or the database that links them to albums. For that I use Restic snapshots, scheduled by Autorestic.

## Set up the two destinations

1. On Synology, [enable SFTP and create a dedicated account](https://github.com/lr101/homelab/blob/main/shared/backup/SETUP_SYNOLOGY.md). Give it access to the intended backup folder. Verify the NAS host key and test the SSH alias `nas` from the laptop.
2. In `shared/backup/.env`, set `DEVICE_FOLDER_PATH` to the absolute host directory, `SHARED_FOLDER_PATH` to the shared directory and `LOCAL_BACKUP_PATH` to the local repository directory. Keep the repository passwords outside Git and store a recovery copy separately.
3. Review the host’s `.autorestic.yml`. Each location selects source files, exclusions and destinations. Check the mounted SSH directory and hook paths before starting the privileged backup container.

```sh
cd ~/homelab/shared/backup
docker compose config --quiet
docker compose up -d
docker compose logs --tail=60 autorestic
```

The shared job runs at **02:10 Berlin time**. The laptops write to local storage and separate NAS folders. The retention rules keep the last five snapshots plus seven daily, four weekly, twelve monthly and seven yearly snapshots. These sets can overlap. Both machines and the NAS share a building, so a separate off-site copy still matters.

## What happens to Nextcloud

On Medion the pre-backup hook enables maintenance mode and dumps MariaDB. The backup skips the Elasticsearch data directory. The final hook turns maintenance mode off. After an interrupted run I check the dump, the snapshot and the application’s maintenance status before declaring success.

## Test a restore without replacing live files

On the ThinkPad, list snapshots and choose one for Glance on the NAS. Replace `SNAPSHOT_ID` with the ID from the listing. Use a fresh destination under the mounted host directory.

```sh
docker exec autorestic autorestic -exec -av -- snapshots
docker exec autorestic autorestic -restore -l glance --from nas --to /data/.restore/glance-test SNAPSHOT_ID
```

Inspect the restored configuration in `thinkpad/.restore/glance-test`. Compare it with the live files and check ownership. A Glance restore tests file recovery. For Nextcloud I also need a matching database dump and a test instance that can open the restored files.

[ThinkPad plan](https://github.com/lr101/homelab/blob/main/thinkpad/.autorestic.yml) · [Medion plan](https://github.com/lr101/homelab/blob/main/medion/.autorestic.yml) · [Restore commands](https://github.com/lr101/homelab/tree/main/shared/backup)
