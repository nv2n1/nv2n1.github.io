---
title: "euphoria(1)"
name: "euphoria"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euphoria/"
description: "euphoria – floating wisps."
---

<p>euphoria – floating wisps.</p> <h2>SYNOPSIS</h2>
<pre><code>euphoria [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--preset/-p number] [--wisps/-i number] [--bgwisps/-b number] [--density/-d number] [--visibility/-v number] [--speed/-s number] [--feedback/-f number] [--feedbackspeed/-e number] [--feedbacksize/-c number] [--wireframe/-w] [--no-wireframe/-W] [--texture/-t number]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;This is about as psychedelic as screensavers get. I thought my Plasma saver was at the top of the scale, but this one is even more nauseating. You'd better find one of those air sickness bags before you stare at this one for too long.&quot;</p>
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
2 - Grid (--grid)
3 - Cubism (--cubism)
4 - Bad math (--badmath)
5 - M-theory (--mtheory)
6 - UHFTEM (--uhftem)
7 - Nowhere (--nowhere)
8 - Echo (--echo)
9 - Kaleidoscope (--kaleidoscope)</pre> <p>Presets that override all options that come before it on the command line. 1 - 9. Default: 1</p> </dd> 
<dt><b>--wisps <i>number</i></b></dt> 
<dd>Number of wisps. 0 - 128. Default: 5</dd> 
<dt><b>--bgwisps <i>number</i></b></dt> 
<dd>Number of background layers. 0 - 128. Default: 0</dd> 
<dt><b>--density <i>number</i></b></dt> 
<dd>Mesh Density. 2 - 1000. Default: 25</dd> 
<dt><b>--visibility <i>number</i></b></dt> 
<dd>Visibility. 1 - 100. Default: 35</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Speed. 1 - 100. Default: 15</dd> 
<dt><b>--feedback <i>number</i></b></dt> 
<dd>Feedback. 0 - 100. Default: 0</dd> 
<dt><b>--feedbackspeed <i>number</i></b></dt> 
<dd>Feedback speed. 1 - 100. Default: 1</dd> 
<dt><b>--feedbacksize <i>number</i></b></dt> 
<dd>Feedback size. 1 - 10. Default: 8</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--texture <i>number</i></b></dt> 
<dd> <pre>0 - None
1 - Plasma (--plasma)
2 - Stringy (--stringy)
3 - Linear (--linear)
4 - random</pre> <p>Default: 2</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Euphoria is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Euphoria is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
