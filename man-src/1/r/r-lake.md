---
title: "r.lake(1)"
name: "r-lake"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-lake/"
description: "r.lake – Fills lake at given point to given level."
---

<p><i></i><b>r.lake</b> - Fills lake at given point to given level.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, hazard, flood</p> <h2>SYNOPSIS</h2>
<p>r.lake r.lake --help r.lake [-no] elevation=name water_level=float [lake=name] [coordinates=east,north] [seed=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Use negative depth values for lake raster map</dd> 
<dt><b>-o</b></dt> 
<dd>Overwrite seed map with result (lake) map</dd> 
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
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>water_level</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Water level</dd> 
<dt><b>lake</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Seed point coordinates <br/> Either this coordinates pair or a seed map have to be specified</dd> 
<dt><b>seed</b>=<i>name</i></dt> 
<dd>Input raster map with given starting point(s) (at least 1 cell &gt; 0) <br/> Either this parameter or a coordinates pair have to be specified</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.lake</i> fills a lake to a target water level from a given start point. The user can think of it as <i>r.grow</i> with additional checks for elevation. The resulting raster map contains cells with values representing lake depth and NULL for all other cells beyond the lake. Lake depth is reported relative to specified water level (specified level = 0 depth).</p>
<p>This module uses a 3x3 moving window approach to find all cells that match three criteria and to define the lake:</p> <ul> <li>cells are below the specified elevation (i.e., water level);</li> <li>cells are connected with an initial cell (seed or coordinates pair value);</li> <li>cells are not NULL or masked.</li>
</ul> <p>The water level must be in DEM units.</p> <h2>NOTES</h2>
<p>The seed (starting) point can be a raster map with at least one cell value greater than zero, or a seed point can be specified as an E, N coordinate pair. If the seed is specified as a coordinate pair, an additional check is done to make sure that the target water level is above the level of the DEM. When a raster map is used as a seed, however, no such checks are done. Specifying a target water level below surface represented by DEM will result in an empty map. Note: a raster lake map created in a previous run can also be used as a seed map for a new run to simulate rising water levels.</p>
<p>The module will create a new map (<b>lake=foo</b>) or can be set to replace the input (<b>seed=bar</b>) map if the <b>-o</b> flag is used. The user can use <b>-o</b> flag to create animations of rising water level without producing a separate map for each frame. An initial seed map must be created to start the sequence, and will be overwritten during subsequent runs with resulting water levels maps (i.e., a single file serves for both input and output).</p>
<p>Negative output (the <b>-n</b> flag) is useful for visualisations in NVIZ. It equals the mapcalc’s expression <i>&quot;negative = 0 - positive&quot;</i>.</p> <h3>r.mapcalc equivalent - for GRASS hackers</h3>
<p>This module was initially created as a script using <i>r.mapcalc</i>. This had some limitations - it was slow and no checks where done to find out required iteration count. The shell script code (using <i>r.mapcalc</i>) used in the original script is shown below: <br/>
</p>
<pre>${seedmap} = if( ${dem}, \
if( if( isnull(${seedmap}),0,${seedmap} &gt; 0), ${wlevel}-${dem}, \
 if( \
  if(isnull(${seedmap}[-1,0]),0, ${seedmap}[-1,0] &gt; 0 &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[-1,1]),0, ${seedmap}[-1,1] &gt; 0 &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[0,1]), 0, ${seedmap}[0,1] &gt; 0  &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[1,1]), 0, ${seedmap}[1,1] &gt; 0  &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[1,0]), 0, ${seedmap}[1,0] &gt; 0  &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[1,-1]),0, ${seedmap}[1,-1] &gt; 0 &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[0,-1]),0, ${seedmap}[0,-1] &gt; 0 &amp;&amp; ${wlevel} &gt; ${dem}) ||\
  if(isnull(${seedmap}[-1,-1]),0, ${seedmap}[-1,-1] &gt; 0 &amp;&amp; ${wlevel} &gt; ${dem}),\
 ${wlevel}-${dem}, null() )))
</pre>
<p>The ${seedmap} variable is replaced by seed map names, ${dem} with DEM map name, and ${wlevel} with target water level. To get single water level, this code block is called with same level numerous times (in a loop) as the lake grows by single cells during single run.</p> <h2>KNOWN ISSUES</h2> <ul> <li>The entire map is loaded into RAM.</li> <li>A completely negative seed map will not work! At least one cell must have a value &gt; 0. Output from r.lake -n <i>cannot</i> be used as input in the next run.</li>
</ul> <h2>EXAMPLE</h2>
<p>Example of small flooding along a street (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=elev_lid792_1m -p
# water accumulation next to street dam
r.lake elev_lid792_1m coordinates=638759.3,220264.1 water_level=113.4 lake=flooding
# draw resulting lake map over shaded terrain map
r.relief input=elev_lid792_1m output=elev_lid792_1m_shade
d.rast elev_lid792_1m_shade
d.rast flooding
d.vect streets_wake
</pre>
<p>Small flooding along a street (<i>r.lake</i>, using Lidar 1m DEM)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc,</i> <i>r.grow,</i> <i>r.plane</i> <i></i></p> <h2>AUTHOR</h2>
<p>Maris Nartiss (maris.nartiss gmail.com)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.lake source code (history)</p>
<p>Latest change: Tuesday Feb 18 17:20:26 2025 in commit: 688e625e7db3be9a465ce99ba25f36d2ebdd5aeb</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
