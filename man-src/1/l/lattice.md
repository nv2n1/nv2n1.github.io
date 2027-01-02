---
title: "lattice(1)"
name: "lattice"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lattice/"
description: "lattice – linked rings."
---

<p>lattice – linked rings.</p> <h2>SYNOPSIS</h2>
<pre><code>lattice [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--preset/-p number] [--longitude/-l number] [--latitude/-L number] [--thick/-t number] [--density/-d number] [--drawdepth/-D number] [--fov/-o number] [--pathrand/-P number] [--speed/-e number] [--texture/-T number] [--smooth/-s] [--no-smooth/-S] [--fog/-f] [--no-fog/-F]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;Fly through an endless world of linked rings. You can choose from several different textures for the rings and alter the comlexity of the lattice structure.&quot;</p>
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
2 - Chainmail (--chainmail)
3 - Brass Mesh (--brassmesh)
4 - Computer (--computer)
5 - Slick (--slick)
6 - Tasty (--tasty)</pre> <p>Presets that override all options that come before it on the command line. 1 - 6. Default: 1</p> </dd> 
<dt><b>--longitude <i>number</i></b></dt> 
<dd>Longitudinal divisions of tori. 4 - 100. Default: 16</dd> 
<dt><b>--latitude <i>number</i></b></dt> 
<dd>Latitudinal divisions of tori. 2 - 100. Default: 8</dd> 
<dt><b>--thick <i>number</i></b></dt> 
<dd>Thickness of tori. 1 - 100. Default: 50</dd> 
<dt><b>--density <i>number</i></b></dt> 
<dd>Density. 1 - 100. Default: 50</dd> 
<dt><b>--drawdepth <i>number</i></b></dt> 
<dd>Depth. 1 - 8. Default: 4</dd> 
<dt><b>--fov <i>number</i></b></dt> 
<dd>Field of view. 10 - 150. Default: 90</dd> 
<dt><b>--pathrand <i>number</i></b></dt> 
<dd>Randomness of camera path. 1 - 10. Default: 7</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed. 1 - 100. Default: 10</dd> 
<dt><b>--texture <i>number</i></b></dt> 
<dd> <pre>0 - None
1 - Industrial (--industrial)
2 - Crystal (--crystal)
3 - Chrome (--chrome)
4 - Brass (--brass)
5 - Shiny (--shiny)
6 - Ghostly (--ghostly)
7 - Circuits (--circuits)
8 - Doughnuts (--doughnuts)
9 - random</pre> <p>Default: 0</p> </dd> 
<dt><b>--smooth</b></dt> 
<dd>Smooth surfaces.</dd> 
<dt><b>--fog</b></dt> 
<dd>Enable fog.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Lattice is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Lattice is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
