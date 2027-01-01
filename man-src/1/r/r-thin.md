---
title: "r.thin(1)"
name: "r-thin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-thin/"
description: "r.thin – Thins non-null cells that denote linear features in a raster map layer."
---

<p><i></i><b>r.thin</b> - Thins non-null cells that denote linear features in a raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster, geometry</p> <h2>SYNOPSIS</h2>
<p>r.thin r.thin --help r.thin input=name output=name [iterations=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name for output raster map</dd> 
<dt><b>iterations</b>=<i>integer</i></dt> 
<dd>Maximal number of iterations <br/> Default: <i>200</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.thin</i> scans the named <i>input</i> raster map layer and thins non-NULL cells that denote linear features into linear features having a single cell width. Raster lines often need to be thinned (skeletonizing raster features) to a single pixel width before they can be transformed to vector data.</p>
<p><i>r.thin</i> will thin only the non-NULL (no data) raster cells of the named <i>input</i> raster map layer within the current geographic region settings. The cell width of the thinned <i>output</i> raster map layer will be equal to the cell resolution of the currently set geographic region. All of the thinned linear features will have the width of a single cell.</p>
<p><i>r.thin</i> will create a new <i>output</i> raster data file containing the thinned linear features. <i>r.thin</i> assumes that linear features are encoded with positive values on a background of NULL’s in the <i>input</i> raster data file, hence it creates a NULL/1 output map.</p> <h2>NOTES</h2>
<p><i>r.thin</i> only creates raster map layers. In order to create a vector map, the user will need to run <i>r.to.vect</i> on the resultant raster map.</p>
<p><i>r.thin</i> may create small spurs or &quot;dangling lines&quot; during the thinning process. These spurs may be removed (after creating a vector map layer) by <i>v.clean</i> (<i>rmdangle</i> tool).</p>
<p>This code implements the thinning algorithm described in &quot;Analysis of Thinning Algorithms Using Mathematical Morphology&quot; by Ben-Kwei Jang and Ronlad T. Chin in <i>Transactions on Pattern Analysis and Machine</i> <i>Intelligence</i>, vol. 12, No. 6, June 1990. The definition Jang and Chin give of the thinning process is &quot;successive removal of outer layers of pixels from an object while retaining any pixels whose removal would alter the connectivity or shorten the legs of the skeleton.&quot;</p>
<p>The skeleton is finally thinned when the thinning process converges; i.e., &quot;no further pixels can be removed without altering the connectivity or shortening the skeleton legs&quot; (p. 541). The authors prove that the thinning process described always converges and produces one-pixel thick skeletons. The number of iterations depends on the original thickness of the object. Each iteration peels off the outside pixels from the object. Therefore, if the object is &lt;= n pixels thick, the algorithm should converge in &lt;= iterations.</p> <h2>EXAMPLE</h2>
<p>To vectorize the raster map <i>streams_derived</i> in the North Carolina sample dataset that represents the stream network derived from the 10m resolution DEM by <i>r.watershed</i>, run: <br/>
</p>
<pre>g.region raster=elevation -p
# create flow accumulation map
r.watershed elevation=elevation accumulation=accum_50K thresh=50000
# extract streams from flow accumulation map
r.mapcalc &quot;streams_from_flow = if(abs(accum_50K) &gt; 1000, 1, null())&quot;
# skeletonize map
r.thin streams_from_flow out=streams_thin
d.mon wx0
d.rast streams_from_flow
d.erase
d.rast streams_thin
</pre>
<p>Raster feature thinning (skeletonizing)</p>
<p>The resulting map cabe optionally vectorized: <br/>
</p>
<pre>r.to.vect streams_thin output=streams_thin type=line
# visualize
d.rast accum_50K
d.vect streams_thin color=red width=2
</pre>
<p>Vectorized stream network after thinning extracted from flow accumulation map</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.to.vect,</i> <i>v.clean,</i> <i>wxGUI vector digitizer,</i> <i>v.build</i> <i></i></p> <h2>AUTHORS</h2>
<p>Olga Waupotitsch, U.S.Army Construction Engineering Research Laboratory</p>
<p>The code for finding the bounding box as well as input/output code was written by Mike Baba (DBA Systems, 1990) and Jean Ezell (USACERL, 1988).</p> <h2>SOURCE CODE</h2>
<p>Available at: r.thin source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
