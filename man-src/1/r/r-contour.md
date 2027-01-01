---
title: "r.contour(1)"
name: "r-contour"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-contour/"
description: "r.contour – Produces a vector map of specified contours from a raster map."
---

<p><i></i><b>r.contour</b> - Produces a vector map of specified contours from a raster map.</p> <h2>KEYWORDS</h2>
<p>raster, surface, contours, vector</p> <h2>SYNOPSIS</h2>
<p>r.contour r.contour --help r.contour [-t] input=name output=name [step=float] [levels=float[,float,...]] [minlevel=float] [maxlevel=float] [cut=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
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
<dd>Name for output vector map</dd> 
<dt><b>step</b>=<i>float</i></dt> 
<dd>Increment between contour levels</dd> 
<dt><b>levels</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>List of contour levels</dd> 
<dt><b>minlevel</b>=<i>float</i></dt> 
<dd>Minimum contour level</dd> 
<dt><b>maxlevel</b>=<i>float</i></dt> 
<dd>Maximum contour level</dd> 
<dt><b>cut</b>=<i>integer</i></dt> 
<dd>Minimum number of points for a contour line (0 -&gt; no limit) <br/> Default: <i>2</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.contour</i> produces a vector map of specified contours from input raster map. Contours can be produced using a comma-separated list of values in <b>levels</b>, or at some regular increment using the <b>step</b> parameter, using <b>minlevel</b> and <b>maxlevel</b> as minimum and maximum contour values, respectively. If no <b>minlevel</b> or <b>maxlevel</b> is specified, the minimum and maximum cell values in the <b>input</b> raster map will be used.</p> <h2>NOTES</h2>
<p><i>r.contour</i> will either step through incremental contours or produce contours from a list of levels, not both. If both a list of levels and a step are specified, the list will be produced and the step will be ignored.</p>
<p>Zero is treated as a valid data value by <i>r.contour</i>.</p>
<p>If a contour level exactly matches a category value in the raster map, the contour line may backtrack on itself, causing illegal arcs to be produced in the output vector map.</p>
<p>The optional <b>cut</b> parameter allows the user to specify a minimum number of raster cells eligilble to be included in a contour line written to the <b>output</b> vector map. It acts like a filter, omitting spurs, single points, etc., making the output more generalized.</p> <h2>EXAMPLES</h2>
<p>In the Spearfish dataset, produce a vector contour map from input raster <i>elevation.dem</i> with contour levels from 1000m to 2000m, 100m contour step, and a minimum of 200 input raster points contributing to the contour line: <br/>
</p>
<pre>r.contour input=elevation.dem output=elevation_dem_contours \
          minlevel=1000 maxlevel=2000 step=100 cut=200
</pre>
<p>For an example of using levels with <i>r.contour</i> this example uses the elevation map from the North Carolina database: <br/>
</p>
<pre>g.region raster=elevation
r.contour in=elevation out=contours levels=60,90,120,150 --o
d.mon wx0
d.rast elevation_shade
d.vect contours color=red
</pre><p><i>Contour lines shown on shaded terrain map</i></p>
<p>For an example of using steps with <i>r.contour</i> this example uses the LiDAR data derived elevation map from the North Carolina database: <br/>
</p>
<pre>g.region raster=elev_lid792_1m -p
r.contour input=elev_lid792_1m output=elev_lid792_1m_contours \
          minlevel=100 maxlevel=150 step=10
</pre> <h2>AUTHORS</h2>
<p>Terry Baker, U.S. Army Construction Engineering Research Laboratory <br/> 3/2001: cut parameter and fixes by Andrea Aime (aaime@libero.it)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.contour source code (history)</p>
<p>Latest change: Monday Dec 22 18:07:47 2025 in commit: cd86ea812e29ba28776cf5a102bf59288f49ce41</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
