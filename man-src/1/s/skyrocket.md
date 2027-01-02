---
title: "skyrocket(1)"
name: "skyrocket"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skyrocket/"
description: "skyrocket – fireworks show."
---

<p>skyrocket – fireworks show.</p> <h2>SYNOPSIS</h2>
<pre><code>skyrocket [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--maxrockets/-m number] [--smoke/-s number] [--explosionsmoke/-S number] [--wind/-w number] [--ambient/-a number] [--stardensity/-d number] [--flare/-f number] [--moonglow/-g number] [--volume/-v number] [--moon/-o] [--no-moon/-O] [--clouds/-c] [--no-clouds/-C] [--earth/-e] [--no-earth/-E] [--illumination/-i] [--no-illumination/-I]</code></pre><h2>DESCRIPTION</h2>
<p>From Terry Walsh (<i>http://reallyslick.com</i>): &quot;The most full-blown fireworks screensaver ever. It has bright lights, smoke trails, clouds that are illuminated by the explosions, sound effects, and plenty of other eye candy. I hope you have a powerful graphics card.&quot;</p>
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
<dt><b>--maxrockets <i>number</i></b></dt> 
<dd>Maximum number of rockets. 1 - 100. Default: 8</dd> 
<dt><b>--smoke <i>number</i></b></dt> 
<dd>Smoke lifespan (in seconds). 0 - 60. Default: 5</dd> 
<dt><b>--explosionsmoke <i>number</i></b></dt> 
<dd>Amount of smoke in explosions (This will create an insane number of particles). 0 - 100. Default: 0</dd> 
<dt><b>--wind <i>number</i></b></dt> 
<dd>Wind speed. 0 - 100. Default: 20</dd> 
<dt><b>--ambient <i>number</i></b></dt> 
<dd>Ambient light. 0 - 100. Default: 10</dd> 
<dt><b>--stardensity <i>number</i></b></dt> 
<dd>Star density. 0 - 100. Default: 20</dd> 
<dt><b>--flare <i>number</i></b></dt> 
<dd>Lens flare brightness. 0 - 100. Default: 20</dd> 
<dt><b>--moonglow <i>number</i></b></dt> 
<dd>Moon glow brightness. 0 - 100. Default: 20</dd> 
<dt><b>--volume <i>number</i></b></dt> 
<dd>Sound effects volume. 0 - 100. Default: 100</dd> 
<dt><b>--moon</b></dt> 
<dd>Show moon. Default: True</dd> 
<dt><b>--clouds</b></dt> 
<dd>Show clouds. Default: True</dd> 
<dt><b>--earth</b></dt> 
<dd>Show earth. Default: True</dd> 
<dt><b>--illumination</b></dt> 
<dd>Show illumination (on clouds and earth). Default: True</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Terry Walsh and Tugrul Galatali.</p>
<p>Skyrocket is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Skyrocket is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Terry Walsh and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
