---
title: "ximgview(1)"
name: "ximgview"
section: "1"
letter: "x"
url: "/docs/linux/man/1-ximgview/"
description: "ximgview – View BMP images from the PNG driver."
---

<p><i></i><b>ximgview</b> - View BMP images from the PNG driver.</p> <h2>KEYWORDS</h2>
<p>display, graphics, raster, vector, visualization</p> <h2>SYNOPSIS</h2>
<p>ximgview ximgview --help ximgview image=name [percent=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>image</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Image file</dd> 
<dt><b>percent</b>=<i>integer</i></dt> 
<dd>Percentage of CPU time to use <br/> Default: <i>10</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>ximgview</i> is a simple X11 image viewer for 32-bpp BMP images, as can be created with the <i>PNG</i> and <i>cairo</i> drivers. The display is continually refreshed.</p> <h2>NOTES</h2>
<p>The display driver must be configure to map the file, with <i>GRASS_RENDER_FILE_MAPPED=TRUE</i>. This ensures that the file will remain a constant size, rather than being truncated whenever it is updated.</p> <h2>EXAMPLE</h2>
<p>(bash shell syntax) <br/>
</p>
<pre>export GRASS_RENDER_FILE=map.bmp
export GRASS_RENDER_WIDTH=640
export GRASS_RENDER_HEIGHT=480
export GRASS_RENDER_IMMEDIATE=PNG
export GRASS_RENDER_FILE_MAPPED=TRUE
export GRASS_RENDER_FILE_READ=TRUE
d.erase
ximgview $GRASS_RENDER_FILE percent=50 &amp;
d.rast elevation.dem
d.vect roads
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>PNG driver,</i> <i>cairo driver,</i> <i>wxpyimgview</i> <i></i> <br/> <i></i> <i>variables</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: ximgview source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
