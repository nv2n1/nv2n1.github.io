---
title: "v.overlay(1)"
name: "v-overlay"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-overlay/"
description: "v.overlay – Overlays two vector maps offering clip, intersection, difference, symmetrical difference, union operators."
---

<p><i></i><b>v.overlay</b> - Overlays two vector maps offering clip, intersection, difference, symmetrical difference, union operators.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, spatial query, clip, difference, intersection, union</p> <h2>SYNOPSIS</h2>
<p>v.overlay v.overlay --help v.overlay [-t] ainput=name [alayer=string] [atype=string[,string,...]] binput=name [blayer=string] [btype=string[,string,...]] operator=string output=name [olayer=string[,string,...]] [snap=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>ainput</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map (A) <br/> Or data source for direct OGR access</dd> 
<dt><b>alayer</b>=<i>string</i></dt> 
<dd>Layer number or name (vector map A) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>atype</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type (vector map A) <br/> Input feature type <br/> Options: <i>line, area, auto</i> <br/> Default: <i>auto</i></dd> 
<dt><b>binput</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map (B) <br/> Or data source for direct OGR access</dd> 
<dt><b>blayer</b>=<i>string</i></dt> 
<dd>Layer number or name (vector map B) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>btype</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type (vector map B) <br/> Input feature type <br/> Options: <i>area</i> <br/> Default: <i>area</i></dd> 
<dt><b>operator</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Operator defines features written to output vector map <br/> Feature is written to output if the result of operation ’ainput operator binput’ is true. Input feature is considered to be true, if category of given layer is defined. <br/> Options: <i>and, or, not, xor</i> <br/> <b>and</b>: also known as ’intersection’ in GIS <br/> <b>or</b>: also known as ’union’ in GIS (only for atype=area) <br/> <b>not</b>: also known as ’difference’ (features from ainput not overlaid by features from binput) <br/> <b>xor</b>: also known as ’symmetrical difference’ (features from either ainput or binput but not those from ainput overlaid by binput (only for atype=area)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>olayer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Output layer for new category, ainput and binput <br/> If 0 or not given, the category is not written <br/> Default: <i>1,0,0</i></dd> 
<dt><b>snap</b>=<i>float</i></dt> 
<dd>Snapping threshold for boundaries <br/> Disable snapping with snap &lt;= 0 <br/> Default: <i>1e-8</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.overlay</i> allows the user to overlay two vector maps. Features in <b>ainput</b> can be lines or areas and are cut with areas in <b>binput</b>. Simple <i>clipping</i> can be performed with the <b>and</b> operator.</p>
<p>If areas in <b>ainput</b> are overlaid with areas in <b>binput</b>, it is sometimes necessary to snap areas of <b>binput</b> to those of <b>ainput</b>, otherwise areas can go missing or many sliver areas can be created. Snapping is enabled by default and can be disabled by setting the <b>snap</b> option to a negative value. Recommended values are between 0.00000001 and 0.0001. Using larger values for snapping can have undesired side-effects, but may sometimes be necessary to get a clean output (see example below). In general, it is recommended to start with a small snapping threshold, gradually increasing the threshold until the result is reasonably clean. Snapping modifies only boundaries in binput, which are snapped to boundaries in ainput. Boundaries in <b>ainput</b> are not modified.</p> <h2>NOTES</h2>
<p>Currently only areas in <b>ainput</b> are supported for the operators <i>or</i> and <i>xor</i>! See also <i>v.select</i>. The operator defines what kind of operation will be done. Features are written to output, if the result of an operation <b>ainput</b> operator <b>binput</b> is true.</p>
<p>If the <i>first</i> number of the <b>olayer</b> option is greater than 0, then the resulting output map has a merged attribute table in the given layer number. The original column names have a prefix (<i>a_</i> and <i>b_</i>) corresponding to <b>ainput</b> and <b>binput</b> map.</p>
<p>If the <i>second</i> number of the <b>olayer</b> option is greater than 0, then the categories of <b>ainput</b> in layer <b>alayer</b> are transferred to the output layer with the second number.</p>
<p>If the <i>third</i> number of the <b>olayer</b> option is greater than 0, then the categories of <b>binput</b> in layer <i>blayer</i> are transferred to the output layer with the third number.</p>
<p>If <b>atype</b>=auto is given than <i>v.overlay</i> determines feature type for <b>ainput</b> from the first found feature.</p> <h2>EXAMPLES</h2>
<p>Preparation of example data (North Carolina sample dataset): <br/>
</p>
<pre># Create an empty box for overlaying to ZIP code vector map
v.mkgrid map=box grid=1,1 position=coor coordinates=584037,201970 box=50000,50000
# set region to ZIP codes and box vector maps
g.region vector=zipcodes_wake,box -p res=100 -a
# enlarge region a bit for &quot;white border&quot; around map in monitor
g.region n=n+1000 s=s-1000 w=w-1000 e=e+1000 -p
d.mon wx0
</pre> <h3>AND operator</h3>
<p>Clipping example (no attribute table is generated here): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=box fill_color=85:130:176
v.overlay -t ainput=box binput=zipcodes_wake operator=and output=v_overlay_AND
d.vect map=v_overlay_AND
</pre><p><i>Figure: v.overlay with AND operator (selected polygons in yellow color)</i></p> <h3>OR operator</h3>
<p>Union example of areas: <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=box fill_color=85:130:176
v.overlay -t ainput=box binput=zipcodes_wake operator=or output=v_overlay_OR
d.vect map=v_overlay_OR
</pre><p><i>Figure: v.overlay with OR operator (selected polygons in yellow color)</i></p> <h3>XOR operator</h3>
<p>Symmetrical difference example: <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=box fill_color=85:130:176
v.overlay -t ainput=box binput=zipcodes_wake operator=xor output=v_overlay_XOR
d.vect map=v_overlay_XOR
</pre><p><i>Figure: v.overlay with XOR operator (selected polygons in yellow color)</i></p> <h3>NOT operator</h3>
<p>Difference example: <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=box fill_color=85:130:176
v.overlay -t ainput=box binput=zipcodes_wake operator=not output=v_overlay_NOT
d.vect map=v_overlay_NOT
</pre><p><i>Figure: v.overlay with NOT operator (selected polygon in yellow color)</i></p> <h3>Overlay operations: AND, OR, NOT, XOR</h3>
<p>ZIP code examples, based on North Carolina sample dataset: <br/>
</p>
<pre># creation of simple dataset
v.extract input=zipcodes_wake output=poly1 where=&quot;cat = 42&quot;
v.extract input=urbanarea output=poly2 where=&quot;cat = 55&quot;
v.overlay ainput=poly1 binput=poly2 operator=and output=poly_1_2_and
v.overlay ainput=poly1 binput=poly2 operator=or  output=poly_1_2_or
v.overlay ainput=poly1 binput=poly2 operator=not output=poly_1_2_not
v.overlay ainput=poly1 binput=poly2 operator=xor output=poly_1_2_xor
</pre><p><i>Figure: v.overlay operations: original input polygons</i></p>
<p><i>Figure: v.overlay results of AND, OR, NOT, XOR operations</i></p> <h3>Polygons overlaid with polygons</h3>
<pre>v.overlay ainput=lake binput=province output=lakeXprovince operator=or
</pre>
<p>Polygon union of urban area and Census 2000 areas (North Carolina dataset): <br/>
</p>
<pre># input maps
d.vect urbanarea
d.vect census_wake2000
# union
v.overlay ain=census_wake2000 bin=urbanarea out=urban_census2000 operator=or
# show result, graphically zooming a subset
g.region n=230400 s=223800 w=655800 e=662400
d.erase
d.vect urban_census2000
# show merged attribute table
v.db.select urban_census2000 where=&quot;cat=108&quot; -v
cat|108
a_cat|98
a_AREA|231001264
a_PERIMETE|67804.305
a_TRACT_|98
a_TRACT_ID|98
a_RINGS_OK|1
a_RINGS_NO|0
a_ID|98
a_FIPSSTCO|37183
a_TRT2000|054108
a_STFID|37183054108
a_TRACTID|541.08
a_TRACT|541.08
b_cat|55
b_OBJECTID|55
b_UA|73261
b_NAME|Raleigh
b_UA_TYPE|UA
</pre><p><i>Figure: v.overlay: Polygon union (right) of urban area (left) and Census 2000 (middle) areas (North Carolina dataset)</i></p>
<p>As can be seen by the resulting large number of centroids on boundaries, the urban areas do not match exactly the Census 2000 areas. In this case a clean result can be obtained by snapping with a threshold of 0.1 m.</p> <h3>Lines overlaid with polygons</h3>
<p>Using the North Carolina sample dataset, we clip the roads map to the area of city of Raleigh, preserving road attributes in layer 1: <br/>
</p>
<pre>g.region vector=zipcodes_wake
# extract Raleigh city:
v.extract in=zipcodes_wake out=raleigh where=&quot;ZIPNAME = ’RALEIGH’&quot;
# clip road network to city polygon:
v.overlay ainput=roadsmajor atype=line binput=raleigh out=roadsmajor_raleigh operator=and olayer=0,1,0
</pre><table> <tr> <td><i>Figure: v.overlay: Line to polygon clipping</i></td> </tr>
</table> <h2>SEE ALSO</h2>
<p><i></i> <i>v.clip,</i> <i>v.db.connect,</i> <i>v.select,</i> <i>g.copy</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Markus Metz <br/> Speedup for large, complex input areas sponsored by mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: v.overlay source code (history)</p>
<p>Latest change: Thursday Apr 23 21:48:09 2026 in commit: 52fd3e332d9c5e27c0d63c9de68424fb5999468d</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
