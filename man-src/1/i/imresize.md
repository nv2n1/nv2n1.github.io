---
title: "imresize(1)"
name: "imresize"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imresize/"
description: "imresize – AME"
---

<p>imresize – AME</p> <h2>SYNOPSIS</h2>
<pre><code>[-v][-a dx[,dy]][-g dx[,dy]][-m dx[,dy]] file.fits ...</code></pre><h2>DESCRIPTION</h2>
<p>Resize FITS and IRAF image files</p>
<p><b>-a</b> dx dy: Mean filter dx x dy pixels</p>
<p><b>-b</b> bitpix: FITS bits per pixel in output image</p>
<p><b>-f</b> factor: Reduce both image dimensions by factor</p>
<p><b>-g</b> dx: Gaussian filter dx pixels square</p>
<p><b>-h</b> halfwidth: Gaussian half-width at half-height</p>
<p><b>-l</b> num: Logging interval in lines</p>
<p><b>-m</b> dx dy: Median filter dx x dy pixels</p>
<p><b>-n</b>: Rotate to North Up East Left</p>
<p><b>-o</b>: Allow overwriting of input image, else write new one</p>
<p><b>-v</b>: Verbose</p>
<p><b>-x</b> factor: Reduce image horizontal dimension by factor</p>
<p><b>-y</b> factor: Reduce image vertical dimension by factor</p>
