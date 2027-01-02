---
title: "spirographx(1)"
name: "spirographx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spirographx/"
description: "spirographx – animated spirographs"
---

<p>spirographx – animated spirographs</p> <h2>SYNOPSIS</h2>
<pre><code>spirographx [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--detail/-d number] [--interval/-i number]</code></pre><h2>DESCRIPTION</h2>
<p>Port of SpirographX by Holmes Futrell &lt;holmes@neatosoftware.com&gt; (http://homepage.mac.com/solidmag/spiro/).</p>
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
<dt><b>--detail <i>number</i></b></dt> 
<dd>Number of line segments. 10 - 100. Default: 45</dd> 
<dt><b>--interval <i>number</i></b></dt> 
<dd>Seconds between random settings change. 5 - 120. Default: 15</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Holmes Futrell and Tugrul Galatali.</p>
<p>SpirographX is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>SpirographX is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Holmes Futrell &lt;holmes@neatosoftware.com&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
