---
title: Recover a file
description: How backups work and what to do if a file goes missing.
topic: homelab
weight: 3
---
## If you deleted a file

1. Open [Nextcloud](https://nextcloud.lr-projects.de/) and select **Files**.
2. Open **Deleted files**.
3. Find the file and select **Restore**.

If you can’t find it, tell Lukas the file name, its folder and when you last saw it. He can look for an older copy. You don’t need to restart anything.

## What gets saved?

The two laptops automatically copy selected app data to local storage and to a separate device called Synology. Each backup captures the data as it was at that time.

The laptops keep several recent copies and a smaller selection of older ones. A file that existed only on your phone or computer won’t be in these backups.

[Technical backup instructions for Lukas](https://github.com/lr101/homelab/tree/main/shared/backup)
