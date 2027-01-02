---
title: "flocks(1)"
name: "flocks"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flocks/"
description: "flocks – floating wisps."
---

<p>flocks – floating wisps.</p> <h2>SYNOPSIS</h2>
<pre><code>flocks [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--preset/-p number] [--leaders/-l number] [--followers/-f number] [--geometry/-g] [--no-geometry/-G] [--size/-i number] [--complexity/-o number] [--speed/-s number] [--stretch/-S number] [--colorfadespeed/-O number] [--chromatek/-k] [--no-chromatek/-K] [--connections/-c] [--no-connections/-C] [--traillength/-t number] [--blur/-b number]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;Here's a 3D variation on a favorite old theme. Try it out with Chromatek's ChromaDepth glasses for a cool 3D effect.&quot;</p>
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
<dd> <pre>1 - Regular (--regular)
2 - Trails (--trails)
3 - Blurred Trails (--blurt)
4 - Blurred Connections (--blurc)</pre> <p>Presets that override all options that come before it on the command line. 1 - 4. Default: 1</p> </dd> 
<dt><b>--leaders <i>number</i></b></dt> 
<dd>Number of leaders. 1 - 100. Default: 4</dd> 
<dt><b>--followers <i>number</i></b></dt> 
<dd>Number of followers. 0 - 10000. Default: 400</dd> 
<dt><b>--geometry</b></dt> 
<dd>Draw blobs instead of dots. Default: True</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Bug size. 1 - 100. Default: 10</dd> 
<dt><b>--complexity <i>number</i></b></dt> 
<dd>Blob complexity. 1 - 10. Default: 1</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed. 1 - 100. Default: 15</dd> 
<dt><b>--stretch <i>number</i></b></dt> 
<dd>Stretch. 0 - 100. Default: 20</dd> 
<dt><b>--colorfadespeed <i>number</i></b></dt> 
<dd>Color fade speed. 0 - 100. Default: 15</dd> 
<dt><b>--chromatek</b></dt> 
<dd>ChromaDepth glasses. Default: False</dd> 
<dt><b>--connections</b></dt> 
<dd>Show connections. Default: False</dd> 
<dt><b>--traillength <i>number</i></b></dt> 
<dd>Trail length. 0 - 250. Default: 0</dd> 
<dt><b>--blur <i>number</i></b></dt> 
<dd>Motion Blur. 0 - 100. Default: 0</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Flocks is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Flocks is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
