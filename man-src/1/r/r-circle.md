---
title: "r.circle(1)"
name: "r-circle"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-circle/"
description: "r.circle – Creates a raster map containing concentric rings around a given point."
---

<p><i></i><b>r.circle</b> - Creates a raster map containing concentric rings around a given point.</p> <h2>KEYWORDS</h2>
<p>raster, buffer, geometry, circle</p> <h2>SYNOPSIS</h2>
<p>r.circle r.circle --help r.circle [-b] output=name coordinates=east,north [min=float] [max=float] [multiplier=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Generate binary raster map <br/> Generate binary pattern only (useful for creating mask)</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>coordinates</b>=<i>east,north</i> <b>[required]</b></dt> 
<dd>The coordinate of the center (east,north)</dd> 
<dt><b>min</b>=<i>float</i></dt> 
<dd>Minimum radius for ring/circle map (in meters)</dd> 
<dt><b>max</b>=<i>float</i></dt> 
<dd>Maximum radius for ring/circle map (in meters)</dd> 
<dt><b>multiplier</b>=<i>float</i></dt> 
<dd>Data value multiplier</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.circle</i> creates an output raster map centered on the <i>x,y</i> values specified with the <i>coordinate</i> parameter, out to the edge of the current region. The output cell values increase linearly from the specified center. The <i>min</i> and <i>max</i> parameters control the inner and outer output raster map radii, respectively.</p>
<p>The <i>mult</i> parameter can be used to multiply the output raster cells by a common factor. Note that this parameter does not affect the output raster position or size; only the z-values are changed with this parameter.</p>
<p>Binary-output raster maps (solid circles of one value) can be created with the <b>-b</b> flag. Raster maps so created can be used to create binary filters for use in <i>i.ifft</i> (inverse Fourier transformations; apply filter with <i>r.mask</i>).</p> <h2>EXAMPLES</h2>
<p>Generate a raster circle at current map center with a radius of 300m and outwardly increasing raster values: <br/>
</p>
<pre>EASTCENTER=`g.region -c |  awk ’ /center easting:/ { print $3 }’`
NORTHCENTER=`g.region -c | awk ’ /center northing:/ { print $3 }’`
r.circle output=circle coordinate=${EASTCENTER},${NORTHCENTER} max=300
</pre>
<p>Generate a binary raster ring around current map center with an inner radius of 500m and an outer radius of 1000m: <br/>
</p>
<pre>EASTCENTER=`g.region -c |  awk ’ /center easting:/ { print $3 }’`
NORTHCENTER=`g.region -c | awk ’ /center northing:/ { print $3 }’`
r.circle -b output=circle coordinate=${EASTCENTER},${NORTHCENTER} min=500 max=1000
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>g.remove,</i> <i>g.rename,</i> <i>i.fft,</i> <i>i.ifft,</i> <i>r.mask</i> <i></i></p> <h2>AUTHORS</h2>
<p>Bill Brown, U.S. Army Construction Engineering Research Laboratory <br/> Additional flag/min/max parameter by Markus Neteler, University of Hannover</p> <h2>SOURCE CODE</h2>
<p>Available at: r.circle source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
