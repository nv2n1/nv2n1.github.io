---
title: "plasma(1)"
name: "plasma"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plasma/"
description: "plasma – oozing plasma."
---

<p>plasma – oozing plasma.</p> <h2>SYNOPSIS</h2>
<pre><code>plasma [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--zoom/-z number] [--focus/-f number] [--speed/-s number] [--resolution/-R number]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;Probably the second most psychedelic screen saver in existence. Just try to picture all those colors moving around.&quot;</p>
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
<dt><b>--zoom <i>number</i></b></dt> 
<dd>Magnification. 1 - 100. Default: 10</dd> 
<dt><b>--focus <i>number</i></b></dt> 
<dd>Focus. 1 - 100. Default: 30</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed. 1 - 100. Default: 20</dd> 
<dt><b>--resolution <i>number</i></b></dt> 
<dd>Resolution. 1 - 100. Default: 25</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Plasma is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Plasma is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
