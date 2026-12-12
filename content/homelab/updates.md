---
aliases: ["/posts/updates/"]
weight: 3
topic: homelab
series: Operate
title: System updates
description: A four-day waiting period for ordinary Debian and Fedora packages.
---
A routine update and a security fix have different costs if I wait. The lab’s update script treats them separately.

A systemd timer runs the checks. Packages identified as security updates are eligible immediately. Other versions have to remain available for 96 hours. If the script can’t classify an update reliably, it holds it back.

## Why track the version?

Suppose a package appears on Monday morning. It would ordinarily become eligible on Friday morning. If a replacement arrives on Thursday, that version has only just appeared. Its own four-day clock starts on Thursday.

This policy applies to host packages. Container updates follow the separate choices in the [service inventory](https://github.com/lr101/homelab#applications).

[Read the update script documentation](https://github.com/lr101/homelab/blob/main/scripts/AUTOMATIC_DELAYED_UPDATES.md)
