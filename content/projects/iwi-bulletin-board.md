---
title: IWI Bulletin Board
description: Push notifications for university course announcements using Node.js, Firebase and Flutter.
weight: 9
---
Checking the computer science faculty (IWI) bulletin board at Hochschule Karlsruhe manually every day meant occasionally missing room changes or short-notice announcements. I built a small notification pipeline so new entries show up as push notifications on my phone instead.

## How it works

- **Backend (`iwi_bulletinboard_backend`)**: a containerized Node.js service running via Docker Compose that polls the public IWI bulletin board on a configurable interval and publishes new posts via Firebase Cloud Messaging.
- **Mobile app (`iwi_bulletinboard`)**: a Flutter client that receives those alerts and displays the course updates in one place.

[Flutter app](https://github.com/lr101/iwi_bulletinboard) · [Notification backend](https://github.com/lr101/iwi_bulletinboard_backend)
