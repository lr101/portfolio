---
title: Picture Collage
description: A hand-written Java tool that arranges hundreds of mixed-size photos into high-resolution posters.
weight: 5
---
I wrote this in Java in 2020 — by hand, before AI coding tools — because I wanted to print a poster from more than 200 photos and could not find a program that did what I needed. Existing collage tools either capped the number of photos, forced every picture into the same aspect ratio or expected manual arrangement.

## Automatic tiling without pre-processing

Point the program at a directory of photos, pick a target width, height and tile shape, and it builds a randomized PNG collage directly from the source files without requiring them to be resized or cropped beforehand. It is designed for large batches — 100+ high-resolution photos outputting print-ready PNGs that can easily exceed 100 MB.

Two tile modes are supported:

- **`Rectangle`**: mixes smaller and larger rectangular tiles to fill the requested pixel width and height.
- **`Hexagon`**: arranges photos into a honeycomb grid defined by output width in pixels and a chosen number of rows.

## Running it

Originally built with Maven and Java 17, I also packaged it as a Docker image (`lrprojects/picture-collage:latest`) that reads `IMAGE_PATH`, `SHAPE`, `WIDTH` and `HEIGHT` from CLI arguments or environment variables.

[Explore PictureCollage on GitHub](https://github.com/lr101/PictureCollage)
