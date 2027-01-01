---
title: "d.title(1)"
name: "d-title"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-title/"
description: "d.title – Create a TITLE for a raster map in a form suitable for display with d.text."
---

<p><i></i><b>d.title</b> - Create a TITLE for a raster map in a form suitable for display with d.text.</p> <h2>KEYWORDS</h2>
<p>display, cartography</p> <h2>SYNOPSIS</h2>
<p>d.title d.title --help d.title [-dfs] map=name [color=string] [size=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Draw title on current display</dd> 
<dt><b>-f</b></dt> 
<dd>Do a fancier title</dd> 
<dt><b>-s</b></dt> 
<dd>Do a simple title</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map</dd> 
<dt><b>color</b>=<i>string</i></dt> 
<dd>Sets the text color <br/> Default: <i>black</i></dd> 
<dt><b>size</b>=<i>float</i></dt> 
<dd>Sets the text size as percentage of the frame’s height <br/> Options: <i>0-100</i> <br/> Default: <i>4.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.title</i> generates to standard output a string which can be used by <i>d.text</i> to draw a TITLE for the raster map layer <i>name</i> in the active display frame on the graphics monitor. Output created by <i>d.title</i> can be redirected into a file, or piped directly into <i>d.text</i> to display the map TITLE created by <i>d.title</i>. The map TITLE created will include the map layer’s name, TITLE, MAPSET, LOCATION_NAME, geographic region boundary coordinates, and cell resolution. If the <b>-d</b> draw flag is used, then <i>d.title</i> will call <i>d.text</i> for you and the title will be automatically rendered to the display.</p> <h2>NOTES</h2>
<p>The text created with <i>d.text</i> will not necessarily fit within the active display frame on the graphics monitor; the user should choose a text size appropriate to this frame.</p> <h2>EXAMPLES</h2>
<p>For example, a user wishing to create a suitable TITLE for the Spearfish, SD <i>soils</i> map layer and to display this TITLE in the active display frame on the graphics monitor might type the following: <br/>
</p>
<pre>d.title map=soils color=red size=5 &gt; TITLE.file
d.text &lt; TITLE.file
</pre>
<p>Alternately, the user might pipe <i>d.title</i> output directly into <i>d.text:</i> <br/>
</p>
<pre>d.title map=soils color=red size=5 | d.text
</pre>
<p>A file created by <i>d.title</i> can be displayed with <i>d.text</i>. Information contained in this file takes precedence over the <i>color</i> and <i>size</i> parameters for <i>d.text</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.font,</i> <i>d.text</i> <i></i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.title source code (history)</p>
<p>Latest change: Thursday May 08 14:17:52 2025 in commit: 3caa352f78f86a51ca463a6f1ba7ffe3db9771df</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
