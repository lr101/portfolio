---
title: LED Matrix Game
description: A 3-day Arduino chase game built on an 84-pixel NeoPixel strip grid during an internship.
weight: 11
---
During a three-day project week at my Vector internship in 2022, I built a small arcade game on an unconventional display — written by hand in C++ for Arduino before AI coding tools.

## Playing a maze on LED strips

The “screen” is an array of 84 addressable NeoPixels arranged as a `14 × 6` grid, controlled with physical push buttons for movement, axis-mode toggling and reset. A hardcoded maze defines which walls block movement in each direction, while the player navigates the corridors trying to stay ahead of a chasing alien driven by a custom queue-based path loop (`ArdoinoQueue.h`).

[Explore Vector_game on GitHub](https://github.com/lr101/Vector_game)
