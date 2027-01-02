---
title: "feedback(1)"
name: "feedback"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feedback/"
description: "feedback – Stirring colors with a jiggling warp."
---

<p>feedback – Stirring colors with a jiggling warp.</p> <h2>SYNOPSIS</h2>
<pre><code>feedback [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--grey/-g] [--saturation/-S number] [--lightness/-L number] [--period/-p number] [--speed/-s number] [--cells/-c number] [--texsize/-t number] [--grid/-i]</code></pre><h2>DESCRIPTION</h2>
<p>Colors are swirled by repeatedly mapping a spring loaded grid to a uniform grid, pulling in colors from the cycling perimeter.</p>
<p>Written by Tugrul Galatali.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--maxfps <i>number</i></b></dt> 
<dd>Set maximum frame rate.</dd> 
<dt><b>--vsync <i>number</i></b></dt> 
<dd>Limit redraws to specified number of vertical refreshes. 0 - 100. Default: 1</dd> 
<dt><b>--dpms <i>number</i></b></dt> 
<dd>Stop rendering new frames if the display is not on. 0 - 1. Default: 1</dd> 
<dt><b>--grey</b></dt> 
<dd>Use greyscale instead of hue wheel.</dd> 
<dt><b>--saturation <i>number</i></b></dt> 
<dd>Set color saturation. 0 - 255. Default: 255</dd> 
<dt><b>--lightness <i>number</i></b></dt> 
<dd>Set color lightness. 0 - 255. Default: 255</dd> 
<dt><b>--period <i>number</i></b></dt> 
<dd>Sets color cycling period in seconds. 0 - 100. Default: 5</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Sets speed of warping grid wobble. 1 - 100. Default: 10</dd> 
<dt><b>--cells <i>number</i></b></dt> 
<dd>Sets height and width of warping grid in powers of 2. 0 - 6. Default: 3</dd> 
<dt><b>--texsize <i>number</i></b></dt> 
<dd>Sets height and width of warped texture in powers of 2. 6 - 12. Default: 8</dd> 
<dt><b>--grid</b></dt> 
<dd>Turns on rendering of the warping grid.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 by Tugrul Galatali.</p>
<p>Feedback is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Feedback is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
