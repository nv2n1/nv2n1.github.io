---
title: "colorfire(1)"
name: "colorfire"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colorfire/"
description: "colorfire – Color-fire-explosion-thing-effect."
---

<p>colorfire – Color-fire-explosion-thing-effect.</p> <h2>SYNOPSIS</h2>
<pre><code>colorfire [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--texture/-t number]</code></pre><h2>DESCRIPTION</h2>
<p>From Andreas Gustafsson (<i>http://www.lysator.liu.se/~sdw/opengl2000.html</i>): &quot;This didn't take me long to do, and I didn't write more than approximately 100 lines of code, but the result is still not that bad!&quot;</p>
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
<dt><b>--texture <i>number</i></b></dt> 
<dd> <pre>0 - None
1 - Smoke (--smoke)
2 - Ripples (--ripples)
3 - Ripples (--smooth)</pre> <p>Default: Random</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999 by Andreas Gustafsson and Tugrul Galatali.</p>
<p>Colorfire is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Colorfire is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Andreas Gustafsson &lt;sdw@lysator.liu.se&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
