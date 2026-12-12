---
aliases: ["/posts/identity/"]
weight: 5
topic: homelab
series: Build
title: Sign-in and certificates
description: Pocket ID for Nextcloud and certificate renewal on Synology.
---
When I open Nextcloud, my browser needs to establish which server it reached. Nextcloud then needs to establish who I am. Separate parts of the lab answer those questions.

## Signing in to Nextcloud

Pocket ID runs on Medion. Nextcloud uses OpenID Connect to delegate sign-in to it. The [Nextcloud configuration](https://github.com/lr101/homelab/tree/main/medion/nextcloud) directs users to the identity provider automatically. The public Traefik route also applies authentication middleware before forwarding requests.

## Renewing the NAS certificate

The NAS has a separate certificate lifecycle. The [Synology setup](https://github.com/lr101/homelab/blob/main/synology/ACME_SETUP.md) uses acme.sh and Cloudflare DNS to prove control of the domain. The client requests a certificate from Let’s Encrypt and deploys it to DSM. Automatic renewal repeats that process before expiry.

Issuing a certificate and installing it are separate operations. The check that matters to a visitor is which certificate DSM actually presents after renewal.
