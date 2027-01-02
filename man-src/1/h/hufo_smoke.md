---
title: "hufo_smoke(1)"
name: "hufo_smoke"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hufo_smoke/"
description: "hufo_smoke – particle smoke effect."
---

<p>hufo_smoke – particle smoke effect.</p> <h2>SYNOPSIS</h2>
<pre><code>hufo_smoke [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--foreground/-f number] [--background/-b number]</code></pre><h2>DESCRIPTION</h2>
<p>From Jeremie Allard (<i>http://hufo.planet-d.net/codefr_us.php</i>): &quot;This little smoke effect is coded with a little particle system done for 'The OpenGL Challenge'.&quot;</p>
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
<dt><b>--foreground <i>number</i></b></dt> 
<dd>Set primary (dense smoke) color using hex color codes. Default: ffffff</dd> 
<dt><b>--background <i>number</i></b></dt> 
<dd>Set secondary (light smoke) color using hex color codes. Default: ffffff</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 by Jeremie Allard and Tugrul Galatali.</p>
<p>hufo_smoke is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>hufo_smoke is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Jeremie Allard (Hufo / N.A.A.) &lt;hufo@planet-d.net&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
