---
title: "wxpyimgview(1)"
name: "wxpyimgview"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxpyimgview/"
description: "wxpyimgview – Views BMP images from the PNG driver."
---

<p><i></i><b>wxpyimgview</b> - Views BMP images from the PNG driver.</p> <h2>KEYWORDS</h2>
<p>display, graphics, raster</p> <h2>SYNOPSIS</h2>
<p>wxpyimgview wxpyimgview --help wxpyimgview image=name [percent=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input image file</dd> 
<dt><b>percent</b>=<i>integer</i></dt> 
<dd>Percentage of CPU time to use <br/> Default: <i>10</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>wxpyimgview</i> is a simple wxWidgets image viewer for 32-bpp BMP images, as can be created with the <i>PNG</i> and <i>cairo</i> drivers. The display is continually refreshed.</p> <h2>NOTES</h2>
<p>The display driver must be configure to map the file, with <i>GRASS_RENDER_FILE_MAPPED=TRUE</i>. This ensures that the file will remain a constant size, rather than being truncated whenever it is updated.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>PNG driver,</i> <i>cairo driver</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: wxpyimgview source code (history)</p>
<p>Latest change: Friday Mar 07 23:20:43 2025 in commit: b94776ae711b613e98849395a1b4635336af9479</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
