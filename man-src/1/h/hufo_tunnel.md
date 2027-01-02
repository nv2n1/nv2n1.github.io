---
title: "hufo_tunnel(1)"
name: "hufo_tunnel"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hufo_tunnel/"
description: "hufo_tunnel – tunnel saver."
---

<p>hufo_tunnel – tunnel saver.</p> <h2>SYNOPSIS</h2>
<pre><code>hufo_tunnel [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--texture/-t number] [--coarseness/-c number] [--sinusoide/-s] [--no-sinusoide/-S] [--wireframe/-w] [--no-wireframe/-W]</code></pre><h2>DESCRIPTION</h2>
<p>From Jeremie Allard (<i>http://hufo.planet-d.net/codefr_us.php</i>): &quot;A rewrited version of my first OpenGL Challenge entry. Something like a rebirth :) After too much month of not participing to this challenge I've done this little entry just to thanks Otry and BlackOrb for this great new website.&quot;</p>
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
<dd> <pre>1 - Swirl (--swirl)
2 - Marble (--marble)</pre> <p>Default: 1</p> </dd> 
<dt><b>--coarseness <i>number</i></b></dt> 
<dd>Coarseness of tunnel interior. 0 - 3. Default: 0</dd> 
<dt><b>--sinusoide</b></dt> 
<dd>Enable sinusoide size. Default: False</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Enable wireframe. Default: False</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 by Jeremie Allard and Tugrul Galatali.</p>
<p>hufo_tunnel is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>hufo_tunnel is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Jeremie Allard (Hufo / N.A.A.) &lt;hufo@planet-d.net&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
