---
title: "flux(1)"
name: "flux"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flux/"
description: "flux – flux fields and stuff."
---

<p>flux – flux fields and stuff.</p> <h2>SYNOPSIS</h2>
<pre><code>flux [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--fluxes/-f number] [--particles/-p number] [--trail/-t number] [--geometry/-g number] [--size/-s number] [--complexity/-c number] [--randomize/-R number] [--expansion/-e number] [--rotation/-o number] [--wind/-w number] [--instability/-i number] [--blur/-b number] [--preset/-P number]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;This screensaver rocks.&quot;</p>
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
<dt><b>--fluxes <i>number</i></b></dt> 
<dd>Number of flux fields. 1 - 100. Default: 1</dd> 
<dt><b>--particles <i>number</i></b></dt> 
<dd>Particles per field. 1 - 1000. Default: 20</dd> 
<dt><b>--trail <i>number</i></b></dt> 
<dd>Trail length of particles. 3 - 10000. Default: 40</dd> 
<dt><b>--geometry <i>number</i></b></dt> 
<dd> <pre>0 - Points (--points)
1 - Spheres (--spheres)
2 - Lights (--lights)</pre> <p>Type of geometry. 0 - 2. Default: 2</p> </dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Particle Size. 1 - 100. Default: 15</dd> 
<dt><b>--complexity <i>number</i></b></dt> 
<dd>Sphere Complexity. 0 - 100. Default: 3</dd> 
<dt><b>--randomize <i>number</i></b></dt> 
<dd>Frequency of randomization. 0 - 100. Default: 0</dd> 
<dt><b>--expansion <i>number</i></b></dt> 
<dd>Expansion rate. 0 - 100. Default: 40</dd> 
<dt><b>--rotation <i>number</i></b></dt> 
<dd>Rotation rate. 0 - 100. Default: 30</dd> 
<dt><b>--wind <i>number</i></b></dt> 
<dd>Crosswind speed. 0 - 100. Default: 20</dd> 
<dt><b>--instability <i>number</i></b></dt> 
<dd>Instability. 0 - 100. Default: 20</dd> 
<dt><b>--blur <i>number</i></b></dt> 
<dd>Motion Blur. 0 - 100. Default: 0</dd> 
<dt><b>--preset <i>number</i></b></dt> 
<dd> <pre>1 - Regular (--regular)
2 - Hypnotic (--hypnotic)
3 - Insane (--insane)
4 - Sparklers (--sparklers)
5 - Paradigm (--paradigm)
6 - Fusion (--fusion)</pre> <p>Presets that override all options that come before it on the command line. 1 - 6. Default: 1</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Flux is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Flux is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
