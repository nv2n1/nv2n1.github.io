---
title: "v.distance(1)"
name: "v-distance"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-distance/"
description: "v.distance – Finds the nearest element in vector map ’to’ for elements in vector map ’from’."
---

<p><i></i><b>v.distance</b> - Finds the nearest element in vector map ’to’ for elements in vector map ’from’.</p> <h2>KEYWORDS</h2>
<p>vector, distance, database, attribute table</p> <h2>SYNOPSIS</h2>
<p>v.distance v.distance --help v.distance [-pas] from=name [from_layer=string] [from_type=string[,string,...]] to=name [to_layer=string] [to_type=string[,string,...]] [output=name] [dmax=float] [dmin=float] upload=string[,string,...] [column=name[,name,...]] [to_column=name] [table=name] [separator=character] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print output to stdout, don’t update attribute table <br/> First column is always category of ’from’ feature called from_cat</dd> 
<dt><b>-a</b></dt> 
<dd>Calculate distances to all features within the threshold <br/> Output may be written to stdout using the ’-p’ flag or uploaded to a new table created by the ’table’ option; multiple ’upload’ options may be used.</dd> 
<dt><b>-s</b></dt> 
<dd>Print output as square matrix (only possible for one single upload variable)</dd> 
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
<dt><b>from</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of existing vector map (from) <br/> Or data source for direct OGR access</dd> 
<dt><b>from_layer</b>=<i>string</i></dt> 
<dd>Layer number or name (from) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>from_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type (from) <br/> Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>to</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of existing vector map (to) <br/> Or data source for direct OGR access</dd> 
<dt><b>to_layer</b>=<i>string</i></dt> 
<dd>Layer number or name (to) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>to_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type (to) <br/> Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map containing lines connecting nearest elements</dd> 
<dt><b>dmax</b>=<i>float</i></dt> 
<dd>Maximum distance or -1 for no limit <br/> Map units, meters for ll <br/> Default: <i>-1</i></dd> 
<dt><b>dmin</b>=<i>float</i></dt> 
<dd>Minimum distance or -1 for no limit <br/> Map units, meters for ll <br/> Default: <i>-1</i></dd> 
<dt><b>upload</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Values describing the relation between two nearest features <br/> Options: <i>cat, dist, to_x, to_y, to_along, to_angle, to_attr</i> <br/> <b>cat</b>: category of the nearest feature <br/> <b>dist</b>: minimum distance to nearest feature <br/> <b>to_x</b>: x coordinate of the nearest point on the ’to’ feature <br/> <b>to_y</b>: y coordinate of the nearest point on the ’to’ feature <br/> <b>to_along</b>: distance to the nearest point on the ’to’ feature along that linear feature <br/> <b>to_angle</b>: angle along the nearest linear feature in the ’to’ map, measured CCW from the +x axis, in radians, between -Pi and Pi inclusive <br/> <b>to_attr</b>: attribute of nearest feature given by to_column option</dd> 
<dt><b>column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Column name(s) where values specified by ’upload’ option will be uploaded</dd> 
<dt><b>to_column</b>=<i>name</i></dt> 
<dd>Column name of nearest feature (used with upload=to_attr)</dd> 
<dt><b>table</b>=<i>name</i></dt> 
<dd>Name for new attribute table</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator for printing output to stdout <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.distance</i> finds the nearest element in vector map (<b>to</b>) for elements in vector map (<b>from</b>). Various information about the vectors’ relationships (distance, category, etc.) may be uploaded to the attribute table attached to the first vector map, or printed to ’stdout’. A new vector map may be created where lines connecting nearest points on features are written. <b>dmin</b> and/or <b>dmax</b> can be used to limit the search radius (in lat-long projects to be given in meters since they are calculated as geodesic distances on a sphere).</p>
<p>For lines to lines, say line A to line B, <i>v.distance</i> calculates the shortest distance of each vertex in A with each segment (not vertex) in B. The module then calculates the shortest distance of each vertex in B to each segment in A. The overall shortest distance of A points to B segments and B points to A segments is used. Additionally, <i>v.distance</i> checks for intersections. In case of intersections, the first intersection found is used and the distance set to zero.</p>
<p>For lines to areas, the distance is set to zero if a line is (partially) inside an area. The first point of the line that is inside the area is used as common point. The distance is also set to zero if the line intersects with the outer ring or any of the inner rings (isles), in which case the fist intersection is used as common point.</p>
<p>For areas to areas, the module checks first for overlap or if one area is (partially) inside the other area. This is computationally quite intensive. If the outer rings of the two areas do not overlap, the distance is calculated as above for lines to lines, treating the outer rings as two lines. Again, the first point encountered falling into an area is used as common point, or the first intersection point.</p>
<p>For anything else than points to lines, there can be several common locations with zero distance, and the common location would then be the result of an overlay consisting of several points, lines, or areas. <i>v.distance</i> selects in these cases a single point, and does not create an overlay like <i>v.overlay</i>. In this implementation, any shared point is as good as any other. Calculating an intersection is costlier than to check if a vertex is inside a polygon. For example, if a vertex of the boundary of the ’to’ area is inside the ’from’ area, it is a common location. For speed reasons, the distance is then set to zero and no further tests are done.</p> <h2>NOTES</h2>
<p>If a nearest feature does not have a category, the attribute column is updated to NULL.</p>
<p>The upload <b>column</b>(s) must already exist. Create one with <i>v.db.addcolumn</i>.</p>
<p>In lat-long projects <i>v.distance</i> gives distances (<i>dist</i>, <i>from_along</i>, and <i>to_along</i>) not in degrees but in meters calculated as geodesic distances on a sphere.</p>
<p>If one or both of the input vector maps are 3D, the user is notified accordingly.</p>
<p>The <i>-p</i> flag prints the results to standard output. By default the output is in form of a linear matrix. If only only variable is uploaded and a square matrix is desired, the user can set the <i>-s</i> flag.</p> <h2>EXAMPLES</h2> <h3>Find nearest lines</h3>
<p>Find <i>nearest lines</i> in vector map &quot;ln&quot; for points from vector map &quot;pnt&quot; within the given threshold and write related line categories to column &quot;linecat&quot; in an attribute table attached to vector map &quot;pnt&quot;: <br/>
</p>
<pre>v.distance from=pnt to=ln upload=cat column=linecat
</pre> <h3>Find nearest area</h3>
<p>For each point from vector map &quot;pnt&quot;, find the <i>nearest area</i> from map &quot;ar&quot; within the given threshold and write the related area categories to column &quot;areacat&quot; in an attribute table attached to vector map &quot;pnt&quot; (in the case that a point falls into an area, the distance is zero): <br/>
</p>
<pre>v.distance from=pnt to=ar upload=cat column=areacat
</pre> <h3>Create a new vector map</h3>
<p>Create a new vector map which contains <i>lines connecting nearest</i> <i>features</i> of maps &quot;pnt&quot; and map &quot;ln&quot;. The resulting vector map can be used for example to connect points to a network as needed for network analysis: <br/>
</p>
<pre>v.distance from=pnt to=ln out=connections upload=dist column=dist
</pre> <h3>Create a new vector map with from and to categories in the attribute table</h3>
<p>Create a new vector map that contains <i>lines connecting nearest</i> <i>features</i> of maps &quot;pnt&quot; and map &quot;ln&quot;, and a new attribute table that contains distances, from and to categories from the input maps: <br/>
</p>
<pre>v.distance from=pnt to=ln out=connections upload=cat,dist column=to_cat,dist table=connections
</pre> <h3>Query information</h3>
<p>Query information from selected point(s). <i>v.distance</i> takes points from a vector map as input instead of stdin. A new vector map with query points has to be created before the map can be analysed.</p>
<p>Create query map (if not present): <br/>
</p>
<pre>echo &quot;123456|654321|1&quot; | v.in.ascii output=pnt
</pre><p>Find nearest features:
</p><pre>v.distance -p from=pnt to=map_to_query upload=cat
</pre> <h3>Point-in-polygon</h3>
<p>The option <b>dmax=0</b> is here important because otherwise for points not falling into any area, the category of the nearest area is recorded. <br/> For each point from vector map &quot;pnt&quot;, find the <i>area</i> from vector map &quot;ar&quot; in which the individual point falls, and write the related area categories to column &quot;areacat&quot; into the attribute table attached to vector map &quot;pnt&quot;: <br/>
</p>
<pre>v.distance from=pnt to=ar dmax=0 upload=cat column=areacat
</pre> <h3>Univariate statistics on results</h3>
<p>Create a vector map containing connecting lines and investigate mean distance to targets. An alternative solution is to use the v.distance upload=dist option to upload distances into the <i>bugs</i> vector directly, then run v.univar on that. Also note you can upload two columns at a time, e.g. v.distance upload=cat,dist column=nearest_id,dist_to_nr. <br/>
</p>
<pre># create working copy
g.copy vect=bugsites,bugs
# add new attribute column to hold nearest archsite category number
v.db.addcolumn map=bugs column=&quot;nrst_arch INTEGER&quot;
v.distance from=bugs to=archsites to_type=point upload=to_attr \
  to_column=cat column=nrst_arch out=vdistance_vectors_raw
# we need to give the lines category numbers, create a table, and create
#  a column in that table to hold the distance data.
v.category vdistance_vectors_raw out=vdistance_vectors type=line op=add
g.remove -f type=vector name=vdistance_vectors_raw
v.db.addtable map=vdistance_vectors column=&quot;length DOUBLE&quot;
v.to.db map=vdistance_vectors option=length column=length
# calculate statistics
v.univar vdistance_vectors column=length
</pre> <h3>Print distance between points</h3>
<p>Example for a Latitude-longitude project (EPSG 4326): <br/>
</p>
<pre># points along the equator
echo &quot;0|-61|1&quot; | v.in.ascii output=pnt1 input=-
echo &quot;0|-58|1&quot; | v.in.ascii output=pnt2 input=-
# here, distances are in degree units
v.distance -p --q from=pnt1 to=pnt2 upload=dist
from_cat|distance
1|3
</pre> <h3>Print distance matrix</h3>
<p>North Carolina sample data</p>
<p>As linear matrix: <br/>
</p>
<pre>v.distance -pa from=hospitals to=hospitals upload=dist,to_attr to_column=NAME separator=tab
from_cat    to_cat  dist    to_attr
1   1   0   Cherry Hospital
1   2   7489.1043632983983  Wayne Memorial Hospital
1   3   339112.17046729225  Watauga Medical Center
1   4   70900.392145909267  Central Prison Hospital
1   5   70406.227393921712  Dorothea Dix Hospital
</pre>
<p>As square matrix (only possible with single upload option): <br/>
</p>
<pre>v.distance -pas from=hospitals to=hospitals upload=dist separator=tab
from_cat to_cat       dist
              1          2          3          4          5 ...
1             0    7489.10  339112.17   70900.39   70406.23 ...
2       7489.10          0  345749.12   76025.46   75538.87 ...
3     339112.17  345749.12          0  274153.19  274558.98 ...
4      70900.39   76025.46  274153.19          0     501.11 ...
5      70406.23   75538.87  274558.98     501.11          0 ...
...
</pre> <h3>Print in JSON</h3>
<pre>v.distance -p from=busroute_a to=busstopsall upload=dist,to_attr to_column=routes format=json
</pre><pre>[
    {
        &quot;from_cat&quot;: 1,
        &quot;to_cat&quot;: 112,
        &quot;distances&quot;: [
            {
                &quot;value&quot;: 0.1428123184481199,
                &quot;name&quot;: &quot;dist&quot;
            },
            {
                &quot;value&quot;: &quot;8,A&quot;,
                &quot;name&quot;: &quot;to_attr&quot;
            }
        ]
    },
    {
        &quot;from_cat&quot;: 2,
        &quot;to_cat&quot;: 44,
        &quot;distances&quot;: [
            {
                &quot;value&quot;: 0.10232660032693719,
                &quot;name&quot;: &quot;dist&quot;
            },
            {
                &quot;value&quot;: &quot;9,A&quot;,
                &quot;name&quot;: &quot;to_attr&quot;
            }
        ]
    }
]
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.distance,</i> <i>v.db.addcolumn,</i> <i>v.what.vect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Janne Soimasuo 1994, University of Joensuu, Faculty of Forestry, Finland <br/> Cmd line coordinates support: Markus Neteler, ITC-irst, Trento, Italy <br/> Updated for 5.1: Radim Blazek, ITC-irst, Trento, Italy <br/> Matrix-like output by Martin Landa, FBK-irst, Trento, Italy <br/> Improved processing speed: Markus Metz <br/> Distance from any feature to any feature: Markus Metz <br/> New table without the -p flag: Huidae Cho Make linear matrix the default for all outputs: Moritz Lennert</p> <h2>SOURCE CODE</h2>
<p>Available at: v.distance source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
