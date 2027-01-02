---
title: "invert_raw_image(1)"
name: "invert_raw_image"
section: "1"
letter: "i"
url: "/docs/linux/man/1-invert_raw_image/"
description: "invert_raw_image – invert 2D image along either or both axes"
---

<p>invert_raw_image – invert 2D image along either or both axes</p> <h2>SYNOPSIS</h2>
<pre><code>invert_raw_image xsize xsize [bytesperpixel]</code></pre><h2>DESCRIPTION</h2>
<p><b>invert_raw_image</b> reads an image from standard input and copies it to standard output, inverting along either or both dimensions according to the arguments.</p>
<p>The parameter <b>xsize</b> specifies the number of pixels in the x-direction. Use a negative number to flip the image along this axis. Ditto for <b>ysize.</b> The number of bytes per pixel defaults to 1 if not specified.</p>
