---
title: "r.path(1)"
name: "r-path"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-path/"
description: "r.path – Traces paths from starting points following input directions."
---

<p><i></i><b>r.path</b> - Traces paths from starting points following input directions.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, cost surface</p> <h2>SYNOPSIS</h2>
<p>r.path r.path --help r.path [-ebcan] input=name format=string [values=name] [raster_path=name] [vector_path=name] [start_coordinates=east,north[,east,north,...]] [start_points=name[,name,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Start bitmask encoded directions from East (e.g., r.terraflow)</dd> 
<dt><b>-b</b></dt> 
<dd>Do not break lines (faster for single-direction bitmask encoding)</dd> 
<dt><b>-c</b></dt> 
<dd>Copy input cell values on output</dd> 
<dt><b>-a</b></dt> 
<dd>Accumulate input values along the path</dd> 
<dt><b>-n</b></dt> 
<dd>Count cell numbers along the path</dd> 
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
<dd>Name of input direction <br/> Direction in degrees CCW from east, or bitmask encoded</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Format of the input direction map <br/> Options: <i>auto, degree, 45degree, bitmask</i> <br/> Default: <i>auto</i> <br/> <b>auto</b>: auto-detect direction format <br/> <b>degree</b>: degrees CCW from East <br/> <b>45degree</b>: degrees CCW from East divided by 45 (e.g. r.watershed directions) <br/> <b>bitmask</b>: bitmask encoded directions (e.g. r.cost -b)</dd> 
<dt><b>values</b>=<i>name</i></dt> 
<dd>Name of input raster values to be used for output <br/> Name of input raster map</dd> 
<dt><b>raster_path</b>=<i>name</i></dt> 
<dd>Name for output raster path map <br/> Name for output raster map</dd> 
<dt><b>vector_path</b>=<i>name</i></dt> 
<dd>Name for output vector path map <br/> Name for output vector map</dd> 
<dt><b>start_coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates of starting point(s) (E,N)</dd> 
<dt><b>start_points</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of starting vector points map(s) <br/> Or data source(s) for direct OGR access</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.path</i> traces a path from starting points following input directions. Such a movement direction map can be generated with <i>r.walk</i>, <i>r.cost</i>, <i>r.slope.aspect</i>, <i>r.watershed</i>, or <i>r.fill.dir</i>, provided that the direction is in degrees, measured counterclockwise from east.</p>
<p>Alternatively, bitmask-encoded directions can be provided where each bit position corresponds to a specific neighbour. A path will continue to all neighbours with their bit set. This means a path can split and merge. Such bitmasked directions can be created with the <b>-b</b> flag of <i>r.cost</i> and <i>r.walk</i>. <br/>
</p>
<pre>Direction encoding for neighbors of x
  135  90  45          7 8 1
  180  x  360          6 x 2
  225 270 315          5 4 3
  degrees           bit positions
  CCW from East
</pre><p>A path stops when the direction is zero or negative, indicating a stop point or outlet.</p><p>The <b>output</b> raster map will show one or more least-cost paths between each user-provided location(s) and the target points (direction ≤ 0). By default, the <b>output</b> will be an integer CELL map with the id of the start points along the least cost path, and null cells elsewhere.</p>
<p>With the <b>-c</b> (<i>copy</i>) flag, the values raster map cell values are copied verbatim along the path. With the <b>-a</b> (<i>accumulate</i>) flag, the accumulated cell value from the starting point up to the current cell is written on output. With either the <b>-c</b> or the <b>-a</b> flags, the <b>raster_path</b> map is created with the same cell type as the <b>values</b> raster map (integer, float or double). With the <b>-n</b> (<i>number</i>) flag, the cells are numbered consecutively from the starting point to the final point. The <b>-c</b>, <b>-a</b>, and <b>-n</b> flags are mutually incompatible.</p>
<p>The <b>start_coordinates</b> parameter consists of map E and N grid coordinates of a starting point. Each x,y pair is the easting and northing (respectively) of a starting point from which a path will be traced following <b>input</b> directions. The <b>start_points</b> parameter can take multiple vector maps containing additional starting points.</p> <h2>NOTES</h2>
<p>The directions are recorded as degrees CCW from East, the Knight’s move of r.cost and r.walk is considered: <br/>
</p>
<pre>       112.5     67.5
157.5  135   90  45   22.5
       180   x   0
202.5  225  270  315  337.5
       247.5     292.5
</pre>
<p>i.e. a cell with the value 135 means the next cell is to the North-West, and a cell with the value 157.5 means that the next cell is to the West-North-West.</p> <h2>EXAMPLES</h2> <h3>Hydrological path</h3>
<p>We are using the full North Carolina sample dataset. First we create the two points from a text file using <i>v.in.ascii</i> module (here the text file is CSV and we are using unix here-file syntax with EOF, in GUI just enter the values directly for the parameter input): <br/>
</p>
<pre>v.in.ascii input=- output=start format=point separator=comma &lt;&lt;EOF
638667.15686275,220610.29411765
638610.78431373,220223.03921569
EOF
</pre>
<p>We need to supply a direction raster map to the <i>r.path</i> module. To get these directions, we use the <i>r.watershed</i> module: <br/>
</p>
<pre>r.watershed elevation=elev_lid792_1m accumulation=accum drainage=drain_dir
</pre>
<p>The directions are categorical and we convert them to degrees using raster algebra: <br/>
</p>
<pre>r.mapcalc &quot;drain_deg = if(drain_dir != 0, 45. * abs(drain_dir), null())&quot;
</pre>
<p>Now we are ready to extract the drainage paths starting at the two points. <br/>
</p>
<pre>r.path input=drain_deg raster_path=drain_path vector_path=drain_path start_points=start
</pre>
<p>Before we visualize the result, we set a color table for the elevation we are using and create a shaded relief map: <br/>
</p>
<pre>r.colors map=elev_lid792_1m color=elevation
r.relief input=elev_lid792_1m output=relief
</pre>
<p>We visualize the input and output data: <br/>
</p>
<pre>d.shade shade=relief color=elev_lid792_1m
d.vect map=drain_path color=0:0:61 width=4 legend_label=&quot;drainage paths&quot;
d.vect map=start color=none fill_color=224:0:0 icon=basic/circle size=15 legend_label=origins
d.legend.vect -b
</pre><p><i>Figure: Drainage paths from two points where directions from</i> <i>r.watershed were used</i></p> <h3>Least-cost path</h3>
<p>We compute bitmask encoded movement directions using <i>r.walk:</i> <br/>
</p>
<pre>g.region swwake_30m -p
# create friction map based on land cover
r.recode input=landclass96 output=friction rules=- &lt;&lt; EOF
1:3:0.1:0.1
4:5:10.:10.
6:6:1000.0:1000.0
7:7:0.3:0.3
EOF
# without Knight’s move
r.walk -b elevation=elev_ned_30m friction=friction output=walkcost \
    outdir=walkdir start_coordinates=635576,216485
r.path input=walkdir start_coordinates=640206,222795 \
    raster_path=walkpath vector_path=walkpath
# with Knight’s move
r.walk -b -k elevation=elev_ned_30m friction=friction output=walkcost_k \
    outdir=walkdir_k start_coordinates=635576,216485
r.path input=walkdir_k start_coordinates=640206,222795 \
    raster_path=walkpath_k vector_path=walkpath_k
# without Knight’s move and without bitmask encoding (single direction)
r.walk elevation=elev_ned_30m friction=friction output=walkcost_s \
    outdir=walkdir_s start_coordinates=635576,216485
r.path input=walkdir_s start_coordinates=640206,222795 \
    raster_path=walkpath_s vector_path=walkpath_s
</pre>
<p>The extracted least-cost path splits and merges on the way from the start point to the stop point (start point for r.walk). Note the gaps in the raster path when using the Knight’s move. <br/>
</p>
<p><i>Figure: Comparison of shortest paths using single directions and</i> <i>multiple bitmask encoded directions without and with Knight’s move</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.basins.fill,</i> <i>r.cost,</i> <i>r.fill.dir,</i> <i>r.mapcalc,</i> <i>r.recode,</i> <i>r.terraflow,</i> <i>r.walk,</i> <i>r.watershed</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz <br/> Multiple path directions sponsored by mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: r.path source code (history)</p>
<p>Latest change: Friday Jan 02 21:25:59 2026 in commit: 83362df5af36c1e7d95fad93dff0a57b4dfde476</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
