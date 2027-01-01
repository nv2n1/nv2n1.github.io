---
title: "r.out.png(1)"
name: "r-out-png"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-png/"
description: "r.out.png – Export a GRASS raster map as a non-georeferenced PNG image."
---

<p><i></i><b>r.out.png</b> - Export a GRASS raster map as a non-georeferenced PNG image.</p> <h2>KEYWORDS</h2>
<p>raster, export, output, PNG</p> <h2>SYNOPSIS</h2>
<p>r.out.png r.out.png --help r.out.png [-tw] input=name output=name [compression=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Make NULL cells transparent</dd> 
<dt><b>-w</b></dt> 
<dd>Output world file</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for new PNG file (use ’-’ for stdout)</dd> 
<dt><b>compression</b>=<i>integer</i></dt> 
<dd>Compression level of PNG file <br/> (0 = none, 1 = fastest, 9 = best) <br/> Options: <i>0-9</i> <br/> Default: <i>6</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.png</i> exports a GRASS raster map in non-georeferenced Portable Network Graphics (PNG) image format, respecting the current region resolution and bounds.</p>
<p>Optionally the user can choose to export a World File (.wld) to provide basic georeferencing support. When used with the transparency flag this can create images useful for KML, TMS, or WMS overlays. (e.g. for use in Google Earth or as OpenLayers tiles) If output is redirected to stdout, the world file will be called png_map.wld.</p> <h2>EXAMPLE</h2>
<p>The example is based on the North Carolina sample data.</p>
<p>Export of the soil map to PNG format with world file: <br/>
</p>
<pre>g.region raster=soils_Kfactor -p
# export PNG file with additional world file
r.out.png input=soils_Kfactor output=soils_Kfactor -w
# verify
gdalinfo soils_Kfactor.png
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.out.gdal,</i> <i>r.out.ppm,</i> <i>r.out.ascii,</i> <i>r.import</i> <i></i></p> <h2>AUTHORS</h2>
<p>Alex Shevlakov <br/> Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.png source code (history)</p>
<p>Latest change: Tuesday May 20 11:33:36 2025 in commit: 8efb37cb1f4948e3e157a34b72071bacc35ec8df</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
