---
title: "openslide-write-png(1)"
name: "openslide-write-png"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openslide-write-png/"
description: "openslide-write-png – Write a region of a virtual slide to a PNG"
---

<p>openslide-write-png – Write a region of a virtual slide to a PNG</p>
 <h2>SYNOPSIS</h2>
<pre><code>openslide-write-png [--help] [--version] slide-file x y level width height output-file</code></pre><h2>DESCRIPTION</h2>
<p>Write a region of the specified <i>level</i> of a virtual slide to a PNG image. <i>x</i> and <i>y</i> are pixel coordinates in level 0, the highest-resolution slide level. <i>width</i> and <i>height</i> are pixel dimensions in the specified <i>level</i>.</p>
<p>The dimensions of each level of a slide can be obtained with <b>openslide-show-properties</b>(1).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display usage summary.  </dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>openslide-write-png</b> returns 0 on success, 1 if an error occurred, or 2 if the arguments are invalid.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2012 Carnegie Mellon University and others</p>
<p>OpenSlide is free software: you can redistribute it and/or modify it under the terms of the</p>
<p>OpenSlide comes with NO WARRANTY, to the extent permitted by law. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>openslide-quickhash1sum</b>(1), <b>openslide-show-properties</b>(1)</p>
