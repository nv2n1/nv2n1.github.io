---
title: "flipx(1)"
name: "flipx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flipx/"
description: "flipx – Flip x axis in a FITS image"
---

<p>flipx – Flip x axis in a FITS image</p> <h2>SYNOPSIS</h2>
<pre><code>flipx &lt;input images&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is an example use of the qfits library. This program expects a list of FITS file names in input. For each input file, it will flip the image contained in the main data section in the X direction, i.e. pixel (i,j) is swapped with pixel (lx-i, j).</p>
<p>The pixel loading mechanism is independent from endian-ness of the local host or FITS pixel type. This program offers a good overview of how to use qfits for pixel-level operations.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>FILES</h2>
<p>Input files shall all comply with FITS format.</p> <h2>BUGS</h2>
<p>Notice that this program does not support cubes or image extensions, but could be easily extended to support that case.</p>
