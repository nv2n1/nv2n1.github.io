---
title: "pbm_findskew(1)"
name: "pbm_findskew"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbm_findskew/"
description: "pbm_findskew – determine text skew angle"
---

<p>pbm_findskew – determine text skew angle</p> <h2>SYNOPSIS</h2>
<pre><code>pbm_findskew [-options] pbmfile</code></pre><h2>DESCRIPTION</h2>
<p>Reads a file in PBM format as input. Writes out the skew angle (in degrees, floating-point decimal). The skew angle is defined as the angle by which the image must be rotated counterclockwise to obtain a normally oriented text with horizontal lines.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-options</b></dt> 
<dd>So far no options are implemented. In the future, <b>pbm_findskew</b> might accept options.  </dd> 
<dt><b>pbmfile</b></dt> 
<dd>Name of a PBM file containing a black/white bitmap.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pnm/">pnm</a></b>(5), <b><a href="/docs/linux/man/1-file/">file</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2005 by yet.</p>
