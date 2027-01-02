---
title: "drempels(1)"
name: "drempels"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drempels/"
description: "drempels – Hallucinatory desktop enhancer."
---

<p>drempels – Hallucinatory desktop enhancer.</p> <h2>SYNOPSIS</h2>
<pre><code>drempels [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--blur/-b number] [--speed/-s number] [--scale/-S number] [--cells/-c number] [--cellresolution/-R number] [--images/-i directory] [--texinterval/-I number] [--texfadeinterval/-f number] [--gentexsize/-g number] [--no-shader/-H]</code></pre><h2>DESCRIPTION</h2>
<p>From Ryan M. Geiss (<i>http://www.geisswerks.com/about_drempels.html</i>): &quot;A hallucinatory desktop enhancer - bring your wallpaper to life with graceful, swirling imagery. Runs beautifully as animated wallpaper, or as a screensaver.&quot;</p>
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
<dt><b>--blur <i>number</i></b></dt> 
<dd>Blurring between frames. 0 - 10. Default: 7</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed of flow, bigger is faster. 0 - 20. Default: 10</dd> 
<dt><b>--scale <i>number</i></b></dt> 
<dd>Scale of flow, bigger is zoomed in. 0 - 20. Default: 10</dd> 
<dt><b>--cells <i>number</i></b></dt> 
<dd>Number of cells (i.e. control points) in width/height in powers of two. 4 - 8. Default: 4</dd> 
<dt><b>--cellresolution <i>number</i></b></dt> 
<dd>Resolution of each cell in powers of two. 4 - 8. Default: 4</dd> 
<dt><b>--images <i>directory</i></b></dt> 
<dd>Cycle through the images in the specified directory.</dd> 
<dt><b>--texinterval <i>number</i></b></dt> 
<dd>Seconds to dwell on each texture. 1 - 3600. Default: 10</dd> 
<dt><b>--texfadeinterval <i>number</i></b></dt> 
<dd>Fade time between subsequent textures, in tenths of second. 1 - 100. Default: 10</dd> 
<dt><b>--gentexsize <i>number</i></b></dt> 
<dd>Resolution of randomly generated textures, in powers of two. 4 - 12. Default: 8</dd> 
<dt><b>--no-shader</b></dt> 
<dd>Disables use of vertex/fragment shaders, in case they do not work as expected.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 by Ryan M. Geiss and Tugrul Galatali.</p>
<p>Drempels is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Drempels is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Ryan M. Geiss and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
