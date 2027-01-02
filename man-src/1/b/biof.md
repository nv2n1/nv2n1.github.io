---
title: "biof(1)"
name: "biof"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biof/"
description: "biof – rotating stack of quads."
---

<p>biof – rotating stack of quads.</p> <h2>SYNOPSIS</h2>
<pre><code>biof [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--preset/-P number] [--lines/-l number] [--points/-p number] [--offangle]</code></pre><h2>DESCRIPTION</h2>
<p>This is an attempt to recreate some of the work of William Latham. Take a look at the program 'organic art' at this site (http://www.artworks.co.uk).</p>
<p>Ported to Linux by Tugrul Galatali.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--maxfps <i>number</i></b></dt> 
<dd>Set maximum frame rate.</dd> 
<dt><b>--vsync <i>number</i></b></dt> 
<dd>Limit redraws to specified number of vertical refreshes. 0 - 100. Default: 1</dd> 
<dt><b>--dpms <i>number</i></b></dt> 
<dd>Stop rendering new frames if the display is not on. 0 - 1. Default: 1</dd> 
<dt><b>--preset <i>number</i></b></dt> 
<dd> <pre>1 - Triangles (--triangles)
2 - Spheres (--spheres)
3 - Big Spheres (--bigspheres)
4 - Points (--points)
5 - Lightmap (--lightmap)</pre> <p>Sets geometry type and resets --lines and --points to the defaults from the original program. 1 - 5. Default: 1</p> </dd> 
<dt><b>--lines <i>number</i></b></dt> 
<dd>Set number of lines (&quot;arms&quot;). 1 - 1024.</dd> 
<dt><b>--points <i>number</i></b></dt> 
<dd>Set number of points per line. 1 - 4096.</dd> 
<dt><b>--offangle</b></dt> 
<dd>Interesting 45 degree view instead of default head on view.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by &lt;hk@dgmr.nl&gt; and Tugrul Galatali.</p>
<p>BioF is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>BioF is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>&lt;hk@dgmr.nl&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
