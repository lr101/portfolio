---
title: Unix File System
description: A mountable FUSE file system built from scratch in C++ for a university operating systems lab.
weight: 6
---
During my university operating systems lab (*Labor Betriebssysteme*, 2021), we built a working, mountable Unix file system from scratch in C++ — completely by hand before AI coding assistants existed.

## Mounting into Linux with FUSE

Rather than simulating file operations inside a toy CLI, the project hooks into Linux through FUSE (`mount.myfs`). Once mounted, normal shell tools can list directories, create files, read and write bytes, rename entries and change permissions through our own `MyFS` callbacks (`getattr`, `mknod`, `open`, `read`, `write`, `truncate`, `rename`, `unlink`, `readdir`, `chmod`, `chown`).

We built both an in-memory version (`MyInMemoryFS`) and a persistent on-disk version (`MyOnDiskFS`) backed by a raw block device container.

## On-disk layout and multi-level inodes

The on-disk file system divides a fixed 512-byte block device into a superblock, a data-block bitmap, an inode bitmap, an inode table and data blocks. Each inode stores standard POSIX metadata alongside an array of block pointers organized in three levels:

- **Direct pointers (4)**: point straight to data blocks for small files.
- **Single-indirect pointers (4)**: point to index blocks holding 128 block addresses each.
- **Double-indirect pointers (2)**: point to two levels of index blocks so larger files can grow dynamically across the disk.

Catch2 unit and integration tests verify allocation, reads, writes, truncation and freeing blocks back into the bitmaps.

[Explore bslab_privat on GitHub](https://github.com/lr101/bslab_privat)
