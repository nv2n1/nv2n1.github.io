---
title: "pixelcity(1)"
name: "pixelcity"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pixelcity/"
description: "pixelcity – Procedural city fly through."
---

<p>pixelcity – Procedural city fly through.</p> <h2>SYNOPSIS</h2>
<pre><code>pixelcity [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--effect_none/-n] [--effect_bloom/-b] [--effect_bloom_radial/-B] [--effect_glass/-g] [--effect_color_cycle/-c] [--wireframe/-w] [--letterbox/-l] [--no-fog/-F]</code></pre><h2>DESCRIPTION</h2>
<p>From Shamus Young (<i>http://code.google.com/p/pixelcity/</i>): A screensaver for Windows which generates and performs a fly-through of a nighttime cityscape.</p>
<p> <br/> * There are no art assets. All content is generated at runtime. <br/> * Aimed at older graphics hardware. The goal is for the program to perform acceptably on machines &quot;five years old or less&quot;. <br/> * Written in C++ using OpenGL. No fragment or vertex shaders are used.</p>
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
<dt><b>--effect_none</b></dt> 
<dd>No scene post processing.</dd> 
<dt><b>--effect_bloom</b></dt> 
<dd>Apply bloom filter to scene. Default.</dd> 
<dt><b>--effect_bloom_radial</b></dt> 
<dd>Apply radial bloom filter to scene.</dd> 
<dt><b>--effect_glass</b></dt> 
<dd>Ethereal rendering of buildings.</dd> 
<dt><b>--effect_color_cycle</b></dt> 
<dd>Buildings glow with alternating colors.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render building outlines.</dd> 
<dt><b>--letterbox</b></dt> 
<dd>Wide screen the scene with letter boxing.</dd> 
<dt><b>--no-fog</b></dt> 
<dd>Disable distance fog.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 by Shamus Young and Tugrul Galatali.</p>
<p>Pixel City is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 3 as published by the Free Software Foundation.</p>
<p>Pixel City is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Shamus Young &lt;shamus -at- shamusyoung dot com&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
