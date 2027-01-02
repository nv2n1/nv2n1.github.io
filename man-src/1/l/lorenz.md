---
title: "lorenz(1)"
name: "lorenz"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lorenz/"
description: "lorenz – Lorenz Attractor."
---

<p>lorenz – Lorenz Attractor.</p> <h2>SYNOPSIS</h2>
<pre><code>lorenz [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--num-points/-n number] [--num-satellites/-s number] [--camera-speed/-c number] [--camera-angle/-a number] [--line-width/-l number] [--line-width-sat/-w number] [--line-cutoff/-o number]</code></pre><h2>DESCRIPTION</h2>
<p>Lorenz Attractor - visualization of the Lorenz Attractor fractal - written by Sören Sonnenburg.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--maxfps <i>number</i></b></dt> 
<dd>Set maximum frame rate.</dd> 
<dt><b>--vsync <i>number</i></b></dt> 
<dd>Limit redraws to specified number of vertical refreshes. 0 - 100. Default: 1</dd> 
<dt><b>--dpms <i>number</i></b></dt> 
<dd>Stop rendering new frames if the display is not on. 0 - 1. Default: 1</dd> 
<dt><b>--lines <i>number</i></b></dt> 
<dd>Number of lines. 100 - 1000000. Default: 100000</dd> 
<dt><b>--num-satellites <i>number</i></b></dt> 
<dd>Number of satellites. 0 - 50. Default: 25</dd> 
<dt><b>--camera-speed <i>number</i></b></dt> 
<dd>Camera Speed. 0 - 100. Default: 30</dd> 
<dt><b>--camera-angle <i>number</i></b></dt> 
<dd>Camera Angle. 5 - 179. Default: 45</dd> 
<dt><b>--line-width <i>number</i></b></dt> 
<dd>Line width of Attractor. 1 - 100. Default: 2</dd> 
<dt><b>--line-width-sat <i>number</i></b></dt> 
<dd>Line width of Satellites. 1 - 100. Default: 16</dd> 
<dt><b>--line-cutoff <i>number</i></b></dt> 
<dd>Line Approximation Quality (Lower is better). 0 - 100. Default: 20</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 by Sören Sonnenburg.</p>
<p>Euphoria is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 (or any later version).</p>
<p>Euphoria is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Lorenz Attractor written by Sören Sonnenburg. Contact sonne@debian.org or visit http://sonnenburgs.de/soeren .</p>
