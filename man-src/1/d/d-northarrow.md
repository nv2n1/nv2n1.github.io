---
title: "d.northarrow(1)"
name: "d-northarrow"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-northarrow/"
description: "d.northarrow – Displays a north arrow on the graphics monitor."
---

<p><i></i><b>d.northarrow</b> - Displays a north arrow on the graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, cartography, map annotations, arrow</p> <h2>SYNOPSIS</h2>
<p>d.northarrow d.northarrow --help d.northarrow [-twr] [style=string] [at=x,y] [rotation=float] [label=string] [color=name] [fill_color=name] [text_color=name] [width=float] [font=string] [fontsize=float] [path=name] [charset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Draw the symbol without text</dd> 
<dt><b>-w</b></dt> 
<dd>Do not rotate text with symbol</dd> 
<dt><b>-r</b></dt> 
<dd>Use radians instead of degrees for rotation</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>style</b>=<i>string</i></dt> 
<dd>North arrow style <br/> Options: <i>1a, 1b, 2, 3, 4, 5, 6, 7a, 7b, 8a, 8b, 9, fancy_compass, basic_compass, arrow1, arrow2, arrow3, star</i> <br/> Default: <i>1a</i> <br/> <b> 1a</b>: Two color arrowhead <br/> <b> 1b</b>: Two color arrowhead with circle <br/> <b> 2</b>: Narrow with blending N <br/> <b> 3</b>: Long with small arrowhead <br/> <b> 4</b>: Inverted narrow inside a circle <br/> <b> 5</b>: Triangle and N inside a circle <br/> <b> 6</b>: Arrowhead and N inside a circle <br/> <b> 7a</b>: Tall half convex arrowhead <br/> <b> 7b</b>: Tall half concave arrowhead <br/> <b> 8a</b>: Thin arrow in a circle <br/> <b> 8b</b>: Fat arrow in a circle <br/> <b> 9</b>: One color arrowhead <br/> <b> fancy_compass</b>: Fancy compass <br/> <b> basic_compass</b>: Basic compass <br/> <b> arrow1</b>: Simple arrow <br/> <b> arrow2</b>: Thin arrow <br/> <b> arrow3</b>: Fat arrow <br/> <b> star</b>: 4-point star</dd> 
<dt><b>at</b>=<i>x,y</i></dt> 
<dd>Screen coordinates of the rectangle’s top-left corner <br/> (0,0) is lower-left of the display frame <br/> Options: <i>0-100</i> <br/> Default: <i>85.0,15.0</i></dd> 
<dt><b>rotation</b>=<i>float</i></dt> 
<dd>Rotation angle in degrees (counter-clockwise) <br/> Default: <i>0</i></dd> 
<dt><b>label</b>=<i>string</i></dt> 
<dd>Displayed letter on the top of arrow <br/> Default: <i>N</i></dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Line color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>black</i></dd> 
<dt><b>fill_color</b>=<i>name</i></dt> 
<dd>Fill color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>black</i></dd> 
<dt><b>text_color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet</dd> 
<dt><b>width</b>=<i>float</i></dt> 
<dd>Line width <br/> Default: <i>0</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>fontsize</b>=<i>float</i></dt> 
<dd>Font size <br/> Options: <i>1-360</i> <br/> Default: <i>14</i></dd> 
<dt><b>path</b>=<i>name</i></dt> 
<dd>Path to font file</dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Text encoding (only applicable to TrueType fonts)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.northarrow</i> displays a north arrow symbol at the given screen coordinates. If no coordinates are given it will draw the north arrow in the bottom right of the display. It can draw the north arrow in a number of styles (see the wiki page for details). With certain styles of north arrow label ’N’ is displayed by default, and can be changed with option <b>label</b>, for example for different languages. The label can be hidden with <b>-t</b> flag.</p>
<p>North arrow can be rotated, for example to align with true north, not grid north. The angle in degrees counter-clockwise (or radians with <b>-r</b> flag) can be specified with option <b>rotation</b>. Label is rotated together with the arrow, unless flag <b>-w</b> is specified.</p> <h2>EXAMPLES</h2>
<p>Display a north arrow symbol as a basic compas with label NORTH, rotated by 8 degrees with label, with black line and gray fill: <br/>
</p>
<pre>d.mon wx0
d.northarrow style=basic_compas rotation=8 label=NORTH -w color=black fill_color=gray
d.mon -r
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.barscale,</i> <i>d.graph,</i> <i>d.grid,</i> <i>d.legend</i> <i></i></p> <h2>AUTHORS</h2>
<p>Hamish Bowman, <i>Department of Geology, University of Otago, New Zealand</i> <br/> Improvements as part of GSoC 2016 by Adam Laza, <i>CTU in Prague</i></p> <h2>SOURCE CODE</h2>
<p>Available at: d.northarrow source code (history)</p>
<p>Latest change: Tuesday Feb 11 14:24:00 2025 in commit: bd67b98c0880c588e271f114b749ae14fa3e0466</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
