---
title: "v.what.vect(1)"
name: "v-what-vect"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-what-vect/"
description: "v.what.vect – Uploads vector values at positions of vector points to the table."
---

<p><i></i><b>v.what.vect</b> - Uploads vector values at positions of vector points to the table.</p> <h2>KEYWORDS</h2>
<p>vector, sampling, database, position, querying, attribute table</p> <h2>SYNOPSIS</h2>
<p>v.what.vect v.what.vect --help v.what.vect map=name [layer=string] column=name query_map=name [query_layer=string] query_column=name [dmax=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector points map for which to edit attributes <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to be updated with the query result</dd> 
<dt><b>query_map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map to be queried <br/> Or data source for direct OGR access</dd> 
<dt><b>query_layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>query_column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to be queried</dd> 
<dt><b>dmax</b>=<i>float</i></dt> 
<dd>Maximum query distance in map units (meters for ll) <br/> Default: <i>0.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.what.vect</i> transfers attributes from the <b>query_map</b>’s attribute table into the <b>map</b>’s attribute table. The module can be used to transfer attributes from the table of a polygon map into the attribute table of a point vector map, as well as the other way around, i.e., from a point map into the attribute table of a polygon map (See examples). The script is based on <i>v.distance</i>.</p> <h2>NOTES</h2>
<p>The upload <b>column</b> into which the query results are stored must be present in <b>map</b>. Use <i>v.db.addcolumn</i> to add one if needed.</p>
<p>Use the <b>dmax</b> parameter to control the query distance tolerance, i.e., how far <b>map</b>’s points/centroids can be from the <b>query_map</b> features. For further options, use <i>v.distance</i>.</p>
<p>In case of a multipoint input <b>map</b> with several points having the same category number, it can happen that the query result is NULL if the same category number falls into different <b>query_map</b> polygons.</p>
<p>When transferring attributes from a point map into a polygon map, <b>dmax</b> has to be larger than zero, i.e., it will be determined by the distance between query points and polygon centroids. Importantly, distance is in meters for latitude-longitude projects.</p>
<p>In case that one or both input vector maps are 3D, features need to touch also in the 3rd dimension (z coordinate) in order to transfer attributes.</p> <h2>EXAMPLES</h2>
<p>In this example, the ’hospitals’ point map in the North Carolina dataset is copied to the current mapset, a new attribute column is added and the urban names from the ’urbanarea’ polygon map are transferred to hospital points locations in ’myhospitals’ map: <br/>
</p>
<pre>g.copy vect=hospitals,myhospitals
v.db.addcolumn myhospitals column=&quot;urb_name varchar(25)&quot;
v.what.vect myhospitals query_map=urbanarea column=urb_name query_column=NAME
# verification:
v.db.select myhospitals
</pre>
<p>In this example, city names, population data and others from Geonames.org country files are transferred to selected EU CORINE landuse/landcover classes (&quot;Continuous urban fabric&quot;, 111, and &quot;Discontinuous urban fabric&quot;, 112). Note: The example is in UTM projection to which the input maps have been projected beforehand. <br/>
</p>
<pre># extract populated places from geonames
v.extract geonames_IT where=&quot;featurecla=’P’&quot; output=geonames_IT_cities
# add new column
v.db.addcol corine_code111_112_cities column=&quot;gnameid double precision&quot;
# transfer geonameid (3000m maximal distance between points and centroids)
v.what.vect corine_code111_112_cities query_map=geonames_IT_cities column=gnameid \
            query_column=geonameid dmax=3000
# now gnameid can be used for v.db.join to join further
# attributes from geonames.org
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.db.addcolumn,</i> <i>v.db.select,</i> <i>v.distance,</i> <i>v.rast.stats,</i> <i>v.what.rast,</i> <i>v.what.rast3,</i> <i>v.vect.stats</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.what.vect source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
