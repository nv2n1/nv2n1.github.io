---
title: "sundancer2(1)"
name: "sundancer2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sundancer2/"
description: "sundancer2 – rotating stack of quads."
---

<p>sundancer2 – rotating stack of quads.</p> <h2>SYNOPSIS</h2>
<pre><code>sundancer2 [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--quad_count/-q number] [--speed/-s number] [--transparency/-t number] [--foreground/-f number] [--background/-b number] [--reverse/-e] [--no-reverse/-E]</code></pre><h2>DESCRIPTION</h2>
<p>Neat rotation effects from rotation and skewing stack of transparent squares.</p>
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
<dt><b>--quad_count <i>number</i></b></dt> 
<dd>Set number of stacked quads. 1 - 300. Default: 150</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Rotational speed. 1 - 40. Default: 20</dd> 
<dt><b>--transparency <i>number</i></b></dt> 
<dd>Percentage of transparency. 1 - 100. Default: 75</dd> 
<dt><b>--foreground <i>number</i></b></dt> 
<dd>Color for the top of the heap using hex color codes. 000000 - ffffff. Default: ffff00</dd> 
<dt><b>--background <i>number</i></b></dt> 
<dd>Color for the bottom of the heap using hex color codes. 000000 - ffffff. Default: ff0000</dd> 
<dt><b>--reverse</b></dt> 
<dd>Reverse rotation occasionally. Default: False</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Dirk Songuer and Tugrul Galatali.</p>
<p>Sundancer2 is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>Sundancer2 is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Dirk Songuer &lt;delax@sundancerinc.de&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
