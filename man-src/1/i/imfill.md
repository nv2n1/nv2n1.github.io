---
title: "imfill(1)"
name: "imfill"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imfill/"
description: "imfill – AME"
---

<p>imfill – AME</p> <h2>SYNOPSIS</h2>
<pre><code>[-v][-a dx[,dy]][-g dx[,dy]][-m dx[,dy]] file.fits ...</code></pre><h2>DESCRIPTION</h2>
<p>Fill bad pixels in FITS and IRAF image files</p>
<p><b>-a</b> dx dy: Mean filter dx x dy pixels</p>
<p><b>-b</b> num: Bad pixel value (default is BLANK or <b>-9999</b>)</p>
<p><b>-f</b> file: FITS file with zeroes except at bad pixels</p>
<p><b>-g</b> dx x dy: Gaussian filter dx x dy pixels</p>
<p><b>-h</b> halfwidth: Gaussian half-width at half-height</p>
<p><b>-l</b> num: Logging interval in lines</p>
<p><b>-m</b> dx dy: Median filter dx x dy pixels</p>
<p><b>-o</b>: Allow overwriting of input image, else write new one</p>
<p><b>-p</b> num [num]: Minimum [maximum] good pixel value</p>
<p><b>-v</b>: Verbose</p>
