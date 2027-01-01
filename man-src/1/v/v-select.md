---
title: "v.select(1)"
name: "v-select"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-select/"
description: "v.select – Selects features from vector map (A) by features from other vector map (B)."
---

<p><i></i><b>v.select</b> - Selects features from vector map (A) by features from other vector map (B).</p> <h2>KEYWORDS</h2>
<p>vector, geometry, spatial query</p> <h2>SYNOPSIS</h2>
<p>v.select v.select --help v.select [-tcr] ainput=name [alayer=string] [atype=string[,string,...]] binput=name [blayer=string] [btype=string[,string,...]] output=name operator=string [relate=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
<dt><b>-c</b></dt> 
<dd>Do not skip features without category</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse selection</dd> 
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
<dd>Name of input vector map <br/> Input vector map from which to select features (A)</dd> 
<dt><b>alayer</b>=<i>string</i></dt> 
<dd>Layer number (vector map A) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>atype</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type (vector map A) <br/> Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>binput</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Query vector map (B)</dd> 
<dt><b>blayer</b>=<i>string</i></dt> 
<dd>Layer number (vector map B) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>btype</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type (vector map B) <br/> Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>operator</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Operator defines required relation between features <br/> A feature is written to output if the result of operation ’ainput operator binput’ is true. An input feature is considered to be true, if category of given layer is defined. <br/> Options: <i>overlap, equals, disjoint, intersects, touches, crosses, within, contains, overlaps, relate</i> <br/> Default: <i>overlap</i> <br/> <b>overlap</b>: features partially or completely overlap <br/> <b>equals</b>: features are spatially equals (using GEOS) <br/> <b>disjoint</b>: features do not spatially intersect (using GEOS) <br/> <b>intersects</b>: features spatially intersect (using GEOS) <br/> <b>touches</b>: features spatially touches (using GEOS) <br/> <b>crosses</b>: features spatially crosses (using GEOS) <br/> <b>within</b>: feature A is completely inside feature B (using GEOS) <br/> <b>contains</b>: feature B is completely inside feature A (using GEOS) <br/> <b>overlaps</b>: features spatially overlap (using GEOS) <br/> <b>relate</b>: feature A is spatially related to feature B (using GEOS, requires ’relate’ option)</dd> 
<dt><b>relate</b>=<i>string</i></dt> 
<dd>Intersection Matrix Pattern used for ’relate’ operator</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.select</i> allows the user to select features from a vector map by features from another one.</p>
<p>Supported operators (without GEOS; using GRASS’ own algorithm):</p> <dl> 
<dt>•</dt> 
<dd><b>overlap</b> - features partially or completely overlap (GEOS equivalent: intersects)</dd>
</dl><p>Supported operators (internally using GEOS - Geometry Engine, Open Source):</p><ul> <li><b>equals</b> - features are spatially equals</li> <li><b>disjoint</b> - features do not spatially intersect</li> <li><b>intersects</b> - features spatially intersect (equivalent to native ’overlap’)</li> <li><b>touches</b> - features spatially touches</li> <li><b>crosses</b> - features spatially crosses</li> <li><b>within</b> - feature A is completely inside feature B</li> <li><b>contains</b> - feature B is completely inside feature A</li> <li><b>overlaps</b> - features spatially overlap</li> <li><b>relate</b> - feature A is spatially related to feature B</li>
</ul> <h2>NOTES</h2>
<p>Only features with category numbers will be considered. If required the <i>v.category</i> module can be used to add them. Typically boundaries do not need to be given a category number, as an area’s attributes are inherited from the centroid. Typically points, lines, and centroids will always want to have a cat number. E.g. take a road which separates two farms. It is ambiguous as to which farm an attribute that is attached to the road belongs to. The boundary only needs a cat number if it will hold its own attributes, such as road name or pavement form. A centroid in each paddock holds the information with respect to ownership, area, etc.</p> <h2>EXAMPLES</h2>
<p>Preparation of example data (North Carolina sample dataset): <br/>
</p>
<pre># Create an grid for overlaying to ZIP code vector map
v.mkgrid map=boxgrid grid=10,10 position=coor \
         coordinates=583600,201500 box=5000,5000
# set region to ZIP codes and boxgrid vector maps
g.region vector=zipcodes_wake,boxgrid -p res=100 -a
# enlarge region a bit for &quot;white border&quot; around map in monitor
g.region n=n+1000 s=s-1000 w=w-1000 e=e+1000 -p
d.mon wx0
</pre> <h3>OVERLAP: features partially or completely overlap (using GRASS)</h3>
<p>Select grid boxes (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=boxgrid fill_color=85:130:176
v.select ainput=boxgrid binput=zipcodes_wake output=v_select_OVERLAP operator=overlap
d.vect map=v_select_OVERLAP
d.vect map=zipcodes_wake type=boundary color=255:255:50
</pre><p>v.select with OVERLAP operator: selected grid boxes shown in yellow (using GRASS method)</p> <h3>OVERLAPS features spatially overlap (using GEOS)</h3>
<p>Select grid boxes (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=boxgrid fill_color=85:130:176
v.select ainput=boxgrid binput=zipcodes_wake output=v_select_OVERLAPS operator=overlaps
d.vect map=v_select_OVERLAPS
d.vect map=zipcodes_wake type=boundary color=255:255:50
</pre><p>v.select with OVERLAPS operator: selected grid boxes shown in yellow (using GEOS method)</p> <h3>DISJOINT: features do not spatially intersect (using GEOS)</h3>
<p>Select grid boxes (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=boxgrid fill_color=85:130:176
v.select ainput=boxgrid binput=zipcodes_wake output=v_select_DISJOINT operator=disjoint
d.vect map=v_select_DISJOINT
d.vect map=zipcodes_wake type=boundary color=255:255:50
</pre><p>v.select with DISJOINT operator: selected grid boxes shown in yellow</p> <h3>EQUALS: features are spatially equals (using GEOS)</h3>
<p>Select zipcode polygon (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
v.extract input=zipcodes_wake where=ZIPCODE_ID=35 output=zipcodeID35
v.select ainput=zipcodes_wake binput=zipcodeID35 output=v_select_EQUALS operator=equals
d.vect map=v_select_EQUALS
d.vect map=zipcodes_wake type=boundary color=255:255:50
</pre><p>v.select with EQUALS operator: selected grid boxes shown in yellow</p> <h3>INTERSECTS: features spatially intersect (using GEOS)</h3>
<p>Select zipcode polygons (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=boxgrid fill_color=85:130:176
v.select ainput=zipcodes_wake binput=boxgrid output=v_select_INTERSECTS operator=intersects
d.vect map=v_select_INTERSECTS
d.vect map=boxgrid type=boundary color=255:255:50
</pre><p>v.select with INTERSECTS operator: selected grid boxes shown in yellow</p> <h3>TOUCHES: features spatially touches (using GEOS)</h3>
<p>Select polygons (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=zipcodeID35 fill_color=85:130:176
v.select ainput=zipcodes_wake binput=zipcodeID35 output=v_select_TOUCHES operator=touches
d.vect map=v_select_TOUCHES
d.vect map=zipcodes_wake type=boundary color=255:255:50
</pre><p>v.select with TOUCHES operator: selected polygons shown in yellow (blue: input polygon)</p> <h3>CROSSES: features spatially crosses (using GEOS)</h3>
<p>Select zipcode polygons by lines (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=busroute1 color=200:27:27 width=3
v.select ainput=zipcodes_wake binput=busroute1 output=v_select_CROSSES operator=crosses
d.vect map=v_select_CROSSES
d.vect map=zipcodes_wake type=boundary color=255:255:50
d.vect map=busroute1 color=200:27:27 width=3
</pre><p>v.select with CROSSES operator: selected polygons shown in yellow (red: input lines)</p> <h3>WITHIN feature A is completely inside feature B (using GEOS)</h3>
<p>Select zipcode polygons (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=boundary_county fill_color=85:130:176
v.select ainput=zipcodes_wake binput=boundary_county output=v_select_WITHIN operator=within
d.vect map=v_select_WITHIN
</pre><p>v.select with WITHIN operator: selected polygons shown in yellow (blue: input polygons)</p> <h3>CONTAINS feature B is completely inside feature A (using GEOS)</h3>
<p>Select zipcode polygon (North Carolina sample dataset):</p> <h3>CONTAINS with polygons</h3>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=zipcodeID35 fill_color=85:130:176
v.select ainput=zipcodes_wake binput=zipcodeID35 \
         output=v_select_CONTAINS_pol operator=contains
d.vect map=v_select_CONTAINS
</pre><p>v.select with CONTAINS operator: selected polygon shown in yellow (blue: input polygon, not visible)</p> <h3>CONTAINS with points</h3>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=hospitals fill_color=195:31:31 icon=basic/cross3 size=10
v.select ainput=zipcodes_wake binput=hospitals \
         output=v_select_CONTAINS_pnts operator=contains
d.vect map=v_select_CONTAINS_pnts
d.vect map=hospitals fill_color=195:31:31 icon=basic/cross3 size=10
</pre><p>v.select with CONTAINS operator: selected polygons shown in yellow (red: input points)</p> <h3>RELATE feature A is spatially related to feature B (using GEOS)</h3>
<p>This operator additionally requires the <b>relate</b> parameter (in other GIS called ’ST_Relate’). This operator allows calculating the Dimensionally Extended nine-Intersection Model (DE-9IM). In the following one example: Select polygon with ’TOUCHES’ operator (North Carolina sample dataset): <br/>
</p>
<pre>d.vect map=zipcodes_wake fill_color=0:128:0
d.vect map=zipcodeID35 fill_color=85:130:176
v.select ainput=zipcodeID35 binput=zipcodes_wake \
         output=v_select_TOUCHES_relate operator=relate relate=’T********’
d.vect map=v_select_TOUCHES
</pre>
<p>The result of relate=’T********’ is the same as seen above in the example ’TOUCHES’. See the DE-9IM page for related operators and their definition.</p> <h3>Extraction of points falling into a polygon</h3>
<p>Extract fire stations (points) falling into urban area (polygon) - North Carolina data set (point in polygon test): <br/>
</p>
<pre>v.select ainput=firestations binput=urbanarea output=urban_firestations \
         operator=overlap
</pre> <h3>Extraction of lines overlapping with a polygon</h3>
<p>Extract railroad lines from zip code map overlapping with the urban area (line in polygon test): <br/>
</p>
<pre>v.select ainput=railroads binput=urbanarea \
         output=railroads_in_urbanarea operator=overlap
</pre> <h3>Extraction of areas overlapping with a line</h3>
<p>Extract those areas from zip code map which overlap with railroads (polygon on line test): <br/>
</p>
<pre># first add a tiny buffer around railroad lines:
v.buffer input=railroads output=railroads_buf20m \
  distance=20
v.select ainput=zipcodes_wake binput=railroads_buf20m \
  output=zipcodes_wake_railroads operator=overlap
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category,</i> <i>v.clip,</i> <i>v.overlay,</i> <i>v.extract</i> <i></i></p>
<p>GRASS SQL interface <br/> GEOS - Geometry Engine, Open Source</p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> GEOS support by Martin Landa, Czech Technical University in Prague, Czech Republic <br/> ZIP code examples by Carol X. Garzon-Lopez, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.select source code (history)</p>
<p>Latest change: Monday Feb 09 18:47:00 2026 in commit: 8cec756bc3c21c1086ba7c09dfda94b6a0e82f04</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
