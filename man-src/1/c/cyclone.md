---
title: "cyclone(1)"
name: "cyclone"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyclone/"
description: "cyclone – tornado screen saver."
---

<p>cyclone – tornado screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>cyclone [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--cyclones/-c number] [--particles/-p number] [--size/-i number] [--complexity/-C number] [--speed/-e number] [--stretch/-s] [--no-stretch/-S] [--showcurves/-v] [--no-showcurves/-V]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;This screen saver makes tornadoes on your screen. I wrote it for my storm chasing partner, but you can have it too.&quot;</p>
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
<dt><b>--cyclones <i>number</i></b></dt> 
<dd>Number of cyclones. 1 - 10. Default: 1</dd> 
<dt><b>--particles <i>number</i></b></dt> 
<dd>Particles per cyclone. 1 - 10000. Default: 200</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Particle size. 1 - 100. Default: 7</dd> 
<dt><b>--complexity <i>number</i></b></dt> 
<dd>Cyclone complexity. 1 - 10. Default: 3</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed. 1 - 100. Default: 10</dd> 
<dt><b>--stretch</b></dt> 
<dd>Stretch. Default: True</dd> 
<dt><b>--showcurves</b></dt> 
<dd>Show Curves. Default: False</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Cyclone is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Cyclone is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
