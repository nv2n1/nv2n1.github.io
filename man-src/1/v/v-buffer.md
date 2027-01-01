---
title: "v.buffer(1)"
name: "v-buffer"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-buffer/"
description: "v.buffer – Creates a buffer around vector features of given type."
---

<p><i></i><b>v.buffer</b> - Creates a buffer around vector features of given type.</p> <h2>KEYWORDS</h2>
<p>vector, buffer, area, circle, geometry, line, grow, shrink</p> <h2>SYNOPSIS</h2>
<p>v.buffer v.buffer --help v.buffer [-sct] input=name [layer=string] [cats=range] [where=sql_query] [type=string[,string,...]] output=name [distance=float] [minordistance=float] [angle=float] [column=name] [scale=float] [tolerance=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Make outside corners straight</dd> 
<dt><b>-c</b></dt> 
<dd>Do not make caps at the ends of polylines</dd> 
<dt><b>-t</b></dt> 
<dd>Transfer categories and attributes</dd> 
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
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>distance</b>=<i>float</i></dt> 
<dd>Buffer distance along major axis in map units</dd> 
<dt><b>minordistance</b>=<i>float</i></dt> 
<dd>Buffer distance along minor axis in map units</dd> 
<dt><b>angle</b>=<i>float</i></dt> 
<dd>Angle of major axis in degrees <br/> Default: <i>0</i></dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of column to use for buffer distances</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scaling factor for attribute column values <br/> Default: <i>1.0</i></dd> 
<dt><b>tolerance</b>=<i>float</i></dt> 
<dd>Maximum distance between theoretical arc and polygon segments as multiple of buffer (default 0.01)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.buffer</i> creates a buffer around features of given <b>type</b>, which have a category in the given <b>layer</b>. The <b>tolerance</b> controls the number of vector segments being generated (the smaller the value, the more vector segments are generated).</p> <h2>NOTES</h2>
<p>Internal buffers for areas can be generated with negative distance values (&quot;inward buffer&quot; or &quot;negative buffer&quot; or &quot;shrinking&quot;).</p>
<p><i>v.buffer</i> fusions the geometries of buffers by default. Categories and attribute table will not be transferred (this would not make sense as one buffer geometry can be the result of many different input geometries). To transfer the categories and attributes the user can set the <b>-t</b> flag. This will result in buffers being cut up where buffers of individual input geometries overlap. Each part that is the result of overlapping buffers of multiple geometries will have multiple categories corresponding to those geometries, and multiple buffer areas can have the same category. The buffer for the input feature with category X can thus be retrieved by selecting all buffer areas with category X (see example below).</p>
<p>Buffers for lines and areas are generated using the algorithms from the GEOS library.</p>
<p><i>For advanced users:</i> the built-in buffer algorithm is no longer used, as we use GEOS instead. If GRASS was not compiled with GEOS support or the environmental variable GRASS_VECTOR_BUFFER is defined, then GRASS generates buffers using the built-in buffering algorithm (which is still buggy for some input data).</p>
<p>The options <b>minordistance</b>, <b>angle</b>, <b>tolerance</b> are kept for backward compatibility and have no effect with GEOS buffering.</p> <h3>Corner settings</h3>
<p>The following vector line related corners (also called &quot;cap&quot;) exist:</p> <ul> <li>no cap:      </li> <li>rounded cap:</li> <li>square cap:</li>
</ul><p>By default <i>v.buffer</i> creates rounded buffers (blue color on figure below): Straight corners with caps are created using the <b>-s</b> flag (red color on the figure below), while the <b>-c</b> flag doesn’t make caps at the ends of polylines (green color on the figure below): With a point vector map as input data, square buffers are created instead of round buffers by using the <b>-s</b> flag.</p><h2>EXAMPLES</h2>
<p>All examples are based on the North Carolina sample dataset.</p> <h3>Buffer around input lines</h3>
<pre>v.buffer input=roadsmajor output=roadsmajor_buffer type=line distance=100
</pre><p>Buffer of 100m along the &quot;roadsmajor&quot; lines (map subset, original center line shown in black)</p> <h3>Circles around input points</h3>
<pre>v.buffer input=hospitals output=hospitals_circled type=point distance=2000
</pre><p>Buffer of 2000m around the &quot;hospitals&quot; points (map subset, original points shown in black, new area centroids in red)</p> <h3>Circles around input points with attribute transfer</h3>
<pre>v.buffer input=hospitals output=hospitals_circled type=point distance=1000 -t
# display buffer around hospital with category 36,
# this buffer is composed of several areas:
d.vect map=hospitals_circled type=area layer=1 cats=36
# extract this buffer, dissolving boundaries
v.extract in=hospitals_circled output=hospital_36_circled layer=1 cats=36 -d
</pre> <h3>Buffer around input areas</h3>
<pre>v.buffer input=lakes output=lakes_buffer type=area distance=100
</pre><p>Buffer of 100m around the &quot;lakes&quot; polygons (map subset, original areas shown in black)</p> <h3>Buffer inside input areas</h3>
<p>In this example, an internal buffer (&quot;inward buffer&quot; or &quot;negative buffer&quot;) is generated using a negative <b>distance</b> value: <br/>
</p>
<pre>v.buffer input=lakes output=lakes_buffer type=area distance=-50
</pre><p>Internal buffer of 50m inside the &quot;lakes&quot; polygons (map subset, original areas shown in black) <br/> Not all features are buffered, only the polygons that allow creation inside a topological cleaned polygon.</p> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>GEOS Library</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>r.buffer,</i> <i>v.parallel,</i> <i>v.extract,</i> <i>v.type,</i> <i>v.patch,</i> <i>v.db.connect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> Rewritten by Rosen Matev (with support through the Google Summer of Code program 2008) <br/> Rewritten by Markus Metz (2011, 2012)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.buffer source code (history)</p>
<p>Latest change: Tuesday Dec 23 23:30:51 2025 in commit: 2550be39b3524cf105ce856cb27ac8efaeef1bfb</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
