---
title: Coffee Cup Detector
description: Classical OpenCV computer vision that estimates how full a coffee cup is from an overhead camera.
weight: 7
---
For a university computer vision lab in 2022, I worked on a live camera program that looks straight down into a coffee cup and estimates how full it is. Like my other university projects from that time, everything was written by hand in C++ using classical OpenCV algorithms — no pretrained ML models and before AI coding tools.

## From camera frame to fill percentage

With the camera mounted at a fixed height above the mug, each captured frame runs through a classic image-processing pipeline:

1. Convert the frame to grayscale and apply a median blur to reduce noise.
2. Run Canny edge detection to isolate strong circular contours.
3. Detect candidate circles with the Hough Circle Transform (`HoughCircles`).
4. Group the detected circles into two clusters using `cv::kmeans` — one for the outer rim of the cup and one for the liquid surface inside.

Because the camera distance and cup dimensions are known, the apparent radius of the liquid shrinks as the coffee level drops. Comparing the inner and outer circle radii against a calibrated empty-cup baseline produces a live fill-level estimate.

## What actually happened in practice

In honest testing, the detector only worked reliably under very controlled lighting. Because the geometry is sensitive to small pixel errors, being just a few pixels off on the inner circle could swing the estimated fill level by up to 50%. Even with that quirk, it was a lot of fun to build and a great way to practice classical computer vision pipelines from first principles.

[View the source on GitHub](https://github.com/daniel-seiler/BVLab/tree/main/BVProject)
