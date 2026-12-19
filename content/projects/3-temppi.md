---
title: Temppi
description: My longest-running sensor project — rewritten by hand from Node.js to Kotlin, PostgreSQL and InfluxDB.
featured: true
weight: 4
---
My dad called my first Raspberry Pi “Temppi”, short for Temperature Raspberry Pi. I was about twelve. The name stuck, and the project kept growing with me — written by hand across multiple rewrites long before AI coding tools existed.

## From a Raspberry Pi script to Spring Boot

The earliest version (`REST_Server`, 2021) was a Node.js and Express app backed by MySQL on a Raspberry Pi, polling microcontrollers and serving graphs directly from the Pi. When that outgrew its original setup, I rewrote the backend from scratch in Kotlin with Spring Boot and an OpenAPI definition as `TempServer`.

## Two databases for two jobs

The server answers two very different questions: what kind of sensor is this, and what did it measure over the last week or year?

- **PostgreSQL** stores the structured metadata: sensor IDs, friendly names, sensor types, units and categories.
- **InfluxDB** ingests the raw stream of time-series readings. A daily aggregation task downsamples measurements into hourly averages in a separate bucket (`tempserver_sampled`) so raw data can expire after a short retention window without losing long-term history.

## Sensors and frontends

In the field, ESP8266 (NodeMCU) microcontrollers wired to DS18B20 temperature probes and DHT11 temperature/humidity sensors push readings to the server over HTTP or HTTPS. The server hosts a plain HTML, CSS and JavaScript interface on port `8080` for viewing charts and configuring sensors, and I later added a Flutter client (`temppi_app`) generated from the same OpenAPI spec.

Today `TempServer` runs in Docker on the [ThinkPad](../../homelab/thinkpad/) alongside Home Assistant.

[TempServer](https://github.com/lr101/TempServer) · [Flutter app](https://github.com/lr101/temppi_app) · [Original Node.js server](https://github.com/lr101/REST_Server)

