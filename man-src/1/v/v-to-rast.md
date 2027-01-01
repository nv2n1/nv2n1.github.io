---
title: "v.to.rast(1)"
name: "v-to-rast"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-to-rast/"
description: "v.to.rast – Converts (rasterize) a vector map into a raster map."
---

<p><i></i><b>v.to.rast</b> - Converts (rasterize) a vector map into a raster map.</p> <h2>KEYWORDS</h2>
<p>vector, conversion, raster, rasterization</p> <h2>SYNOPSIS</h2>
<p>v.to.rast v.to.rast --help v.to.rast [-d] input=name [layer=string] [type=string[,string,...]] [cats=range] [where=sql_query] output=name use=string [attribute_column=name] [rgb_column=name] [label_column=name] [value=float] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Create densified lines (default: thin lines) <br/> All cells touched by the line will be set, not only those on the render path</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>use</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Source of raster values <br/> Options: <i>attr, cat, value, z, dir</i> <br/> <b>attr</b>: read values from attribute table <br/> <b>cat</b>: use category values <br/> <b>value</b>: use value specified by value option <br/> <b>z</b>: use z coordinate (points or contours only) <br/> <b>dir</b>: line direction in degrees CCW from east (lines only)</dd> 
<dt><b>attribute_column</b>=<i>name</i></dt> 
<dd>Name of column for ’attr’ parameter (data type must be numeric)</dd> 
<dt><b>rgb_column</b>=<i>name</i></dt> 
<dd>Name of color definition column (with RRR:GGG:BBB entries)</dd> 
<dt><b>label_column</b>=<i>name</i></dt> 
<dd>Name of column used as raster category labels</dd> 
<dt><b>value</b>=<i>float</i></dt> 
<dd>Raster value (for use=value) <br/> Default: <i>1</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.to.rast</i> transforms GRASS vector map layers into GRASS raster map layer format. Optionally, attributes can be converted to raster category labels.</p> <h2>NOTES</h2>
<p>In order to avoid unexpected results, the type of vector features should always be specified. The default is to convert all vector features, but if only e.g. areas should be converted use <i>type=area</i> rather than <i>type=point,line,area</i>.</p>
<p><i>v.to.rast</i> will only affect data in areas lying inside the boundaries of the current geographic region. A grid cell belongs to the area where the grid cell center falls into.</p>
<p>Before running <i>v.to.rast</i>, the user should therefore ensure that the current geographic region is correctly set and that the region resolution is at the desired level.</p>
<p>Either the <i></i><b>column</b> parameter or the <i></i><b>value</b> parameter must be specified. The <i></i><b>use</b> option may be specified alone when using the <i>dir</i> option.</p>
<p><i></i><b>use</b> options are:</p> <ul> <li><i>attr</i> - read values from attribute table (default)</li> <li><i>cat</i> - read values from category</li> <li><i>value</i> - use value specified by <i></i><b>value</b> option</li> <li><i>z</i> - use z coordinate (points or contours only)</li> <li><i>dir</i> - line direction in degrees counterclockwise from east (lines only)</li>
</ul> <p>The <i></i><b>column</b> parameter uses an existing column from the vector map database table as the category value in the output raster map. Existing table columns can be shown by using <i>db.describe</i>.</p>
<p>An empty raster map layer will be created if the vector map layer has not been assigned category/attribute labels (e.g., through use of v.category option=add).</p>
<p>Otherwise:</p> <ul> <li>Labeled areas and/or centroids will produce filled raster coverages with edges that straddle the original area boundary <b>as long as the boundary is NOT</b> <b>labeled</b>. <br/> (Use v.category option=del type=boundary to remove.)</li> <li>Labeled lines and boundaries will produce lines of raster cells which touch the original vector line. This tends to be more aggressive than area-only conversions.</li> <li>Points and orphaned centroids will be converted into single cells on the resultant raster map.</li>
</ul> <p><b>Line directions</b> are given in degrees counterclockwise from east.</p>
<p>Raster category labels are supported for all of <i>use=</i> except <i>use=z</i>.</p>
<p>The <b>-d</b> flag applies only to lines and boundaries, the default is to set only those cells on the render path (thin line).</p>
<p>Boundaries (usually without categories) can be rasterized with <br/>
</p>
<pre>v.to.rast type=boundary layer=-1 use=value
</pre> <h2>EXAMPLES</h2> <h3>Convert a vector map and use column SPEED from attribute table</h3>
<pre>db.describe -c table=vect_map
ncols:3
Column 1: CAT
Column 2: SPEED
Column 3: WIDTH
</pre><pre>v.to.rast input=vect_map output=raster_map attribute_column=SPEED type=line
</pre> <h3>Calculate stream directions from a river vector map (Spearfish)</h3>
<pre>v.to.rast input=streams output=streamsdir use=dir
</pre> <h3>Calculate slope along path</h3>
<p>Using slope and aspect maps, compute slope along a bus route (use full NC sample dataset): <br/>
</p>
<pre>g.region raster=elevation -p
r.slope.aspect elevation=elevation slope=slope aspect=aspect
# compute direction of the bus route
v.to.rast input=busroute11 type=line output=busroute11_dir use=dir
# extract steepest slope values and transform them into slope along path
r.mapcalc &quot;route_slope = if(busroute11, slope)&quot;
r.mapcalc &quot;route_slope_dir = abs(atan(tan(slope) * cos(aspect - busroute11_dir)))&quot;
</pre><p>Slope in degrees along bus route</p> <h3>Convert a vector polygon map to raster including descriptive labels</h3>
<p>In this example, the ZIP code vector map is rasterized (North Carolina sample dataset): <br/>
</p>
<pre># rasterize ZIP codes at 50m raster resolution
g.region vector=zipcodes_wake res=50 -ap
# vector to raster conversion, with category labels
v.to.rast input=zipcodes_wake output=myzipcodes use=attr attribute_column=&quot;ZIPNUM&quot; label_column=&quot;NAME&quot;
</pre> <h3>Convert vector points to raster with raster cell binning</h3>
<p>In this example, the number of schools per raster cell are counted (North Carolina sample dataset): <br/>
</p>
<pre>g.copy vector=schools_wake,myschools_wake
# set computation region for raster binning
g.region vector=myschools_wake res=5000 -p -a
# add new column for counting
v.db.addcolumn myschools_wake column=&quot;value integer&quot;
v.db.update myschools_wake column=value value=1
# verify attributes
v.db.select myschools_wake column=cat,value
v.out.ascii input=myschools_wake output=- column=value
# export and import on the fly, use 4th column (value) as input
v.out.ascii input=myschools_wake output=- column=value | r.in.xyz input=- \
            z=4 output=schools_wake_aggreg method=sum
d.mon wx0
d.rast schools_wake_aggreg
d.vect schools_wake
d.grid 5000
</pre><p>Number of schools per raster cell</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.describe,</i> <i>v.category</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original code: Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> GRASS 6.0 updates: Radim Blazek, ITC-irst, Trento, Italy <br/> Stream directions: Jaro Hofierka and Helena Mitasova <br/> GRASS 6.3 code cleanup and label support: Brad Douglas</p> <h2>SOURCE CODE</h2>
<p>Available at: v.to.rast source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
