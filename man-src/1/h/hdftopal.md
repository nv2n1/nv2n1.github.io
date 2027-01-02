---
title: "hdftopal(1)"
name: "hdftopal"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdftopal/"
description: "hdftopal, paltohdf – convert between a palette in an HDF file and a raw palett e in a non-HDF file"
---

<p>hdftopal, paltohdf – convert between a palette in an HDF file and a raw palett e in a non-HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdftopal hdf-pallette-file raw-pallette-file
paltohdf raw-pallette-file hdf-pallette-file</code></pre><h2>DESCRIPTION</h2>
<p><b>hdftopal</b> converts a palette in an HDF file to a raw palette in an non-HDF file. The raw palette will have 768 bytes with the first 256 bytes representing red intensity values, the second 256 bytes representing green intensity values, and the third 256 bytes representing blue intensity values.</p>
<p><b>paltohdf</b> performs the converse conversion, from raw palette data to the HDF palette format. The raw palette data must have 768 bytes organized in the following order: first, 256 contiguous red intensity values, then 256 contiguous green intensity values, then 256 contiguous blue intensity values. The palette in the HDF file will have the RGB values pixel-interlaced, as follows:</p>
<pre>red-value green-value blue-value red-value green-value blue-value...
</pre><p>This is the standard HDF format for 8-bit palettes.</p><p>If an HDF palette format file is specified that doesn't exist, it is created before the converted data is stored. If an HDF palette format file is specified that already exists, the converted data is appended to the file.</p> <h2>SEE ALSO</h2>
<p><b>hdf</b>(5)</p>
