---
title: "helios(1)"
name: "helios"
section: "1"
letter: "h"
url: "/docs/linux/man/1-helios/"
description: "helios – attraction/repulsion particle effects and some smooth surfaces."
---

<p>helios – attraction/repulsion particle effects and some smooth surfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>helios [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--ions/-i number] [--size/-s number] [--emitters/-e number] [--attracters/-a number] [--speed/-S number] [--cameraspeed/-c number] [--surface/-u] [--no-surface/-U] [--blur/-b number] [--wireframe/-w] [--no-wireframe/-W]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;Throw together some attraction/repulsion particle effects and some smooth surfaces and this is what you get. It's pretty insane &gt;=)&quot;</p>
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
<dt><b>--ions <i>number</i></b></dt> 
<dd>Number of ions. 0 - 30000. Default: 1500</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Ion size. 1 - 100. Default: 10</dd> 
<dt><b>--emitters <i>number</i></b></dt> 
<dd>Number of emitters. 1 - 10. Default: 3</dd> 
<dt><b>--attracters <i>number</i></b></dt> 
<dd>Number of attracters. 1 - 10. Default: 3</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 1 - 100. Default: 10</dd> 
<dt><b>--cameraspeed <i>number</i></b></dt> 
<dd>Camera speed. 0 - 100. Default: 10</dd> 
<dt><b>--surface</b></dt> 
<dd>Helios Surfaces. Default: True</dd> 
<dt><b>--blur</b></dt> 
<dd>Motion Blur. 0 - 100. Default: 10</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Wireframe surfaces. Default: False</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Helios is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Helios is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
