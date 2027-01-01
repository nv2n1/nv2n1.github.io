---
title: "r.to.vect(1)"
name: "r-to-vect"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-to-vect/"
description: "r.to.vect – Converts a raster map into a vector map."
---

<p><i></i><b>r.to.vect</b> - Converts a raster map into a vector map.</p> <h2>KEYWORDS</h2>
<p>raster, conversion, geometry, vectorization</p> <h2>SYNOPSIS</h2>
<p>r.to.vect r.to.vect --help r.to.vect [-svzbct] input=name output=name type=string [column=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Smooth corners of area features</dd> 
<dt><b>-v</b></dt> 
<dd>Use raster values as categories instead of unique sequence (CELL only)</dd> 
<dt><b>-z</b></dt> 
<dd>Write raster values as z coordinate <br/> Table is not created. Currently supported only for points.</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build vector topology <br/> Recommended for massive point conversion</dd> 
<dt><b>-c</b></dt> 
<dd>Move centroids to more central locations within areas <br/> Default: centroids are located anywhere in areas, often close to boundaries</dd> 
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
<dt><b>type</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output feature type <br/> Options: <i>point, line, area</i></dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute column to store value <br/> Name must be SQL compliant <br/> Default: <i>value</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.to.vect</i> scans the named <b>input</b> raster map layer, extracts points, lines or area edge features from it, converts data to GRASS vector format.</p> <h3>Point conversion</h3>
<p>The <i>r.to.vect</i> program extracts data from a GRASS raster map layer and stores output in a new GRASS <i>vector</i> file.</p> <h3>Line conversion</h3>
<p><i>r.to.vect</i> assumes that the <i>input</i> map has been thinned using <i>r.thin</i>.</p>
<p><i>r.to.vect</i> extracts vectors (aka, &quot;arcs&quot;) from a raster map. These arcs may represent linear features (like roads or streams), or may represent area edge features (like political boundaries, or soil mapping units).</p>
<p><i>r.thin</i> and <i>r.to.vect</i> may create excessive nodes at every junction, and may create small spurs or &quot;dangling lines&quot; during the thinning and vectorization process. These excessive nodes and spurs may be removed using <i>v.clean</i>.</p> <h3>Area conversion</h3>
<p><i>r.to.vect</i> first traces the perimeter of each unique area in the raster map layer and creates vector data to represent it. The cell category values for the raster map layer will be used to create attribute information for the resultant vector area edge data.</p>
<p>A true vector tracing of the area edges might appear blocky, since the vectors outline the edges of raster data that are stored in rectangular cells. To produce a better-looking vector map, <i>r.to.vect</i> smoothes the corners of the vector data as they are being extracted. At each change in direction (i.e., each corner), the two midpoints of the corner cell (half the cell’s height and width) are taken, and the line segment connecting them is used to outline this corner in the resultant vector map. (The cell’s cornermost node is ignored.) Because vectors are smoothed by this program, the resulting vector map will not be &quot;true&quot; to the raster map from which it was created. The user should check the resolution of the geographic region (and the original data) to estimate the possible error introduced by smoothing.</p>
<p><i>r.to.vect</i> extracts only area edges from the named raster input file. If the raster map contains other data (i.e., line edges, or point data) the output may be wrong.</p>
<p>By default, area centroids are often located close to boundaries and not in the middle of an area. Centroids can be more centrally located with the <i>-c</i> flag.</p> <h2>EXAMPLES</h2>
<p>The examples are based on the North Carolina sample dataset:</p>
<p><b>Conversion of raster points to vector points:</b></p>
<p>Random sampling of points: <br/>
</p>
<pre>g.region raster=elevation -p
# random sampling of points (note that r.random also writes vector points)
r.random elevation raster_output=elevrand1000 n=1000
r.to.vect input=elevrand1000 output=elevrand1000 type=point
# univariate statistics of sample points
v.univar elevrand1000 column=value type=point
# compare to univariate statistics on original full raster map
r.univar elevation
</pre>
<p><b>Conversion of raster lines to vector lines:</b></p>
<p>Vectorization of streams in watershed basins map: <br/>
</p>
<pre>g.region raster=elevation -p
r.watershed elev=elevation stream=elev.streams thresh=50000
r.to.vect -s input=elev.streams output=elev_streams type=line
# drop &quot;label&quot; column which is superfluous in this example
v.db.dropcolumn map=elev_streams column=label
v.db.renamecolumn map=elev_streams column=value,basin_id
# report length per basin ID
v.report map=elev_streams option=length units=meters sort=asc
</pre>
<p><b>Conversion of raster polygons to vector polygons:</b></p>
<p>Vectorization of simplified landuse class map: <br/>
</p>
<pre>g.region raster=landclass96 -p
# we smooth corners of area features
r.to.vect -s input=landclass96 output=my_landclass96 type=area
v.colors my_landclass96 color=random
</pre> <h2>KNOWN ISSUES</h2>
<p>For type=line the input raster map MUST be thinned by <i>r.thin</i>; if not, <i>r.to.vect</i> may crash.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.thin,</i> <i>v.clean</i> <i></i></p> <h2>AUTHORS</h2>
<p><b>Point support</b> <br/> Bill Brown <br/> <b>Line support</b> <br/> Mike Baba <br/> DBA Systems, Inc. <br/> 10560 Arrowhead Drive <br/> Fairfax, Virginia 22030 <br/> <b>Area support</b> <br/> <i>Original</i> version of <i>r.poly</i>: <br/> Jean Ezell and Andrew Heekin, <br/> U.S. Army Construction Engineering Research Laboratory</p>
<p><i>Modified</i> program for smoothed lines: <br/> David Satnik, Central Washington University <br/> Updated 2001 by Andrea Aime, Modena, Italy <br/> <b>Update</b> <br/> Original r.to.sites, r.line and r.poly merged and updated to 5.7 by Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: r.to.vect source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
