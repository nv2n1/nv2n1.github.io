---
title: "tiff_findskew(1)"
name: "tiff_findskew"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiff_findskew/"
description: "tiff_findskew – determine text skew angle"
---

<p>tiff_findskew – determine text skew angle</p> <h2>SYNOPSIS</h2>
<pre><code>tiff_findskew [-options] TIFF_file</code></pre><h2>DESCRIPTION</h2>
<p>Reads a file in TIFF format as input. Writes out the skew angle (in degrees, floating-point decimal). The skew angle is defined as the angle by which the image must be rotated counterclockwise to obtain a normally oriented text with horizontal lines.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-options</b></dt> 
<dd>So far no options are implemented. In the future, <b>tiff_findskew</b> might accept options.  </dd> 
<dt><b>TIFF_file</b></dt> 
<dd>Name of a TIFF file containing a black/white bitmap. (The file should be readable by <b>libtiff</b> tools.)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtiff/">libtiff</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2005 by yet.</p>
