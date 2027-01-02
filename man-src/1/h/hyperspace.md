---
title: "hyperspace(1)"
name: "hyperspace"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hyperspace/"
description: "hyperspace – Flying through hyper space."
---

<p>hyperspace – Flying through hyper space.</p> <h2>SYNOPSIS</h2>
<pre><code>hyperspace [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--speed/-s number] [--stars/-S number] [--starsize/-t number] [--resolution/-R number] [--depth/-d number] [--fov/-f number] [--no-shader/-H]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;This is a real number cruncher of a screensaver. Computers are getting much more powerful these days, and my old savers don't bring them to their knees like they used to. This one does. Of course, you can still turn the settings way down if you have a pathetic, old computer.&quot;</p>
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
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed of fly through. 1 - 100. Default: 10</dd> 
<dt><b>--stars <i>number</i></b></dt> 
<dd>Number of stars. 0 - 10000. Default: 1000</dd> 
<dt><b>--starsize <i>number</i></b></dt> 
<dd>Size of stars. 1 - 100. Default: 10</dd> 
<dt><b>--resolution <i>number</i></b></dt> 
<dd>Resolution of the goo. 4 - 20. Default: 10</dd> 
<dt><b>--depth <i>number</i></b></dt> 
<dd>Depth of the scene. 1 - 10. Default: 5</dd> 
<dt><b>--fov <i>number</i></b></dt> 
<dd>Field of view. 10 - 150. Default: 10</dd> 
<dt><b>--no-shader</b></dt> 
<dd>Disables use of vertex/fragment shaders, in case they do not work as expected.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 by Terry Walsh and Tugrul Galatali.</p>
<p>Hyperspace is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Hyperspace is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
