---
title: "r.out.ppm(1)"
name: "r-out-ppm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-ppm/"
description: "r.out.ppm – Converts a GRASS raster map to a PPM image file."
---

<p><i></i><b>r.out.ppm</b> - Converts a GRASS raster map to a PPM image file.</p> <h2>KEYWORDS</h2>
<p>raster, export, output</p> <h2>SYNOPSIS</h2>
<p>r.out.ppm r.out.ppm --help r.out.ppm [-gh] input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Output greyscale instead of color</dd> 
<dt><b>-h</b></dt> 
<dd>Suppress printing of PPM header</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for new PPM file (use ’-’ for stdout) <br/> Default: <i>&lt;rasterfilename&gt;.ppm</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.ppm</i> converts a GRASS raster map into a PPM image at the pixel resolution of the CURRENTLY DEFINED REGION. To get the resolution and region settings of the raster map, run:</p>

<pre>g.region -p raster=[mapname]
</pre>
<p>before running <i>r.out.ppm</i>.</p>
<p>By default the PPM file created is 24-bit color, rawbits storage. You can use the <b>-g</b> flag to force <i>r.out.ppm</i> to output an 8-bit greyscale instead. The greyscale conversion uses the NTSC conversion:</p>

<pre>Y = .30*Red + .59*Green + .11*Blue
</pre>
<p>One pixel is written for each cell value, so if ew_res and ns_res differ, the aspect ratio of the resulting image will be off.</p> <h2>NOTES</h2>
<p>A few ppm file comments are written: the name of the GRASS raster map, resolution, etc. Although these are perfectly legal, I’ve found one PD image utility that chokes on them, so if you need a commentless PPM file, use ’out=- &gt; outfile.ppm’. (When sending output to stdout, no comments are written.)</p> <h2>HINTS</h2>
<p>You can create a PNG image with NULL values represented by a transparent background by using the PNG driver with GRASS_RENDER_TRANSPARENT set to TRUE. Alternatively, you can use the <i>pnmtopng</i> program from netpbm to do this: <br/>
</p>
<pre>r.out.ppm raster
pnmtopng -transparent white raster.ppm &gt; raster.png
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.out.file,</i> <i>r.out.ascii,</i> <i>r.out.gdal,</i> <i>r.out.mpeg,</i> <i>r.out.png,</i> <i>r.out.ppm3</i> <i></i></p> <h2>AUTHOR</h2>
<p>Bill Brown, UIUC</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.ppm source code (history)</p>
<p>Latest change: Wednesday Jul 02 11:43:06 2025 in commit: 78b88bc34582428809d4a98ae07e2500953f7333</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
