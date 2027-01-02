---
title: "fieldlines(1)"
name: "fieldlines"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fieldlines/"
description: "fieldlines – simulation of the electric field lines between charged particles."
---

<p>fieldlines – simulation of the electric field lines between charged particles.</p> <h2>SYNOPSIS</h2>
<pre><code>fieldlines [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--ions/-i number] [--stepsize/-s number] [--maxsteps/-m number] [--width/-w number] [--speed/-S number] [--constwidth/-c] [--no-constwidth/-C] [--electric/-e] [--no-electric/-E]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;This is a simulation of the electric field lines between charged particles. Physics never looked so good.&quot;</p>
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
<dd>Number of ions. 1 - 100. Default: 4</dd> 
<dt><b>--stepsize <i>number</i></b></dt> 
<dd>Step length along lines. 1 - 100. Default: 15</dd> 
<dt><b>--maxsteps <i>number</i></b></dt> 
<dd>Max number of steps. 1 - 1000. Default: 100</dd> 
<dt><b>--width <i>number</i></b></dt> 
<dd>Line width. 1 - 100. Default: 30</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed. 1 - 100. Default: 10</dd> 
<dt><b>--constwidth</b></dt> 
<dd>Constant line width. Default: False</dd> 
<dt><b>--electric</b></dt> 
<dd>Electric. Default: False</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Fieldlines is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Fieldlines is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
