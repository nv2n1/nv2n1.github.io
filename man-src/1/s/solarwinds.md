---
title: "solarwinds(1)"
name: "solarwinds"
section: "1"
letter: "s"
url: "/docs/linux/man/1-solarwinds/"
description: "solarwinds – mesmerizing particle effects saver."
---

<p>solarwinds – mesmerizing particle effects saver.</p> <h2>SYNOPSIS</h2>
<pre><code>solarwinds [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--preset/-R number] [--winds/-w number] [--emitters/-e number] [--particles/-p number] [--geometry/-g number] [--size/-s number] [--windspeed/-W number] [--emitterspeed/-E number] [--particlespeed/-P number] [--blur/-b number]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;This is a very mesmerizing particle effects saver. Tweak the settings a little and you'll find that you can achieve an amazing number of different patterns. You can also connect the particles with lines for a very different effect.&quot;</p>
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
2 - Cosmic Strings (--cosmicstrings)
3 - Cold Pricklies (--coldpricklies)
4 - Space Fur (--spacefur)
5 - Jiggly (--jiggy)
6 - Undertow (--undertow)</pre> <p>Presets that override all options that come before it on the command line. 1 - 6. Default: 1</p> </dd> 
<dt><b>--winds <i>number</i></b></dt> 
<dd>Winds. 1 - 10. Default: 1</dd> 
<dt><b>--emitters <i>number</i></b></dt> 
<dd>Emitters per wind. 1 - 1000. Default: 30</dd> 
<dt><b>--particles <i>number</i></b></dt> 
<dd>Particles per wind. 0 - 10000. Default: 2000</dd> 
<dt><b>--geometry <i>number</i></b></dt> 
<dd> <pre>0 - Lights (--lights)
1 - Points (--points)
2 - Lines (--lines)</pre> <p>Type of geometry. 0 - 2. Default: 0</p> </dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Particle Size. 1 - 100. Default: 50</dd> 
<dt><b>--windspeed <i>number</i></b></dt> 
<dd>Wind Speed. 1 - 100. Default: 20</dd> 
<dt><b>--emitterspeed <i>number</i></b></dt> 
<dd>Emitter Speed. 1 - 100. Default: 15</dd> 
<dt><b>--particlespeed <i>number</i></b></dt> 
<dd>Particle Speed. 1 - 100. Default: 10</dd> 
<dt><b>--blur <i>number</i></b></dt> 
<dd>Motion Blur. 0 - 100. Default: 40</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Solarwinds is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Solarwinds is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
