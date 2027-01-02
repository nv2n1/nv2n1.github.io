---
title: "ufoslicer(1)"
name: "ufoslicer"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufoslicer/"
description: "ufoslicer – an UFO:AI map slicer"
---

<p>ufoslicer – an UFO:AI map slicer</p> <h2>SYNOPSIS</h2>
<pre><code>ufoslicer -t N -s N -c -m bspfile</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>UFO Alien Invasion developer tool to slice map files.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> N</dt> 
<dd>= use slice thickness of N units.</dd> 
<dt><b>-s</b> N</dt> 
<dd>= use scale factor of N.</dd> 
<dt><b>-c</b></dt> 
<dd>= create a single contour map.</dd> 
<dt><b>-m</b></dt> 
<dd>= create multiple contour maps.</dd>
</dl>
<p><b>-h</b>|--help = show this help screen.</p> <h2>EXAMPLES</h2>
<p>ufoslicer <b>-t</b> 64 <b>-s</b> 8 maps/farm would slice the map &quot;farm.bsp&quot;, moving by 64 units between slices and would create a 1/8th scale bitmap file.</p>
<p>The default for <b>-t</b> is 64 units.</p>
