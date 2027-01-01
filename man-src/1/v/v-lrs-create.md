---
title: "v.lrs.create(1)"
name: "v-lrs-create"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lrs-create/"
description: "v.lrs.create – Creates a linear reference system."
---

<p><i></i><b>v.lrs.create</b> - Creates a linear reference system.</p> <h2>KEYWORDS</h2>
<p>vector, linear reference system, network</p> <h2>SYNOPSIS</h2>
<p>v.lrs.create v.lrs.create --help v.lrs.create in_lines=name out_lines=name [err=name] points=name [llayer=string] [player=string] lidcol=string pidcol=string [start_mp=string] [start_off=string] [end_mp=string] [end_off=string] [rsdriver=string] [rsdatabase=string] rstable=string [threshold=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>in_lines</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Input vector map containing lines</dd> 
<dt><b>out_lines</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output vector map where oriented lines are written</dd> 
<dt><b>err</b>=<i>name</i></dt> 
<dd>Output vector map of errors</dd> 
<dt><b>points</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Input vector map containing reference points</dd> 
<dt><b>llayer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Line layer <br/> Default: <i>1</i></dd> 
<dt><b>player</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Point layer <br/> Default: <i>1</i></dd> 
<dt><b>lidcol</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Column containing line identifiers for lines</dd> 
<dt><b>pidcol</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Column containing line identifiers for points</dd> 
<dt><b>start_mp</b>=<i>string</i></dt> 
<dd>Column containing milepost position for the beginning of next segment <br/> Default: <i>start_mp</i></dd> 
<dt><b>start_off</b>=<i>string</i></dt> 
<dd>Column containing offset from milepost for the beginning of next segment <br/> Default: <i>start_off</i></dd> 
<dt><b>end_mp</b>=<i>string</i></dt> 
<dd>Column containing milepost position for the end of previous segment <br/> Default: <i>end_mp</i></dd> 
<dt><b>end_off</b>=<i>string</i></dt> 
<dd>Column containing offset from milepost for the end of previous segment <br/> Default: <i>end_off</i></dd> 
<dt><b>rsdriver</b>=<i>string</i></dt> 
<dd>Driver name for reference system table <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>rsdatabase</b>=<i>string</i></dt> 
<dd>Database name for reference system table <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>rstable</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of table where the reference system will be written <br/> New table is created by this module</dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Maximum distance of point to line allowed <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lrs.create</i> generates a LRS (Linear Reference System) from vector line and point data.</p>
<p>It is highly recommended to work with polylines instead of segmented vector lines. The command <i>v.build.polylines</i> creates this map structure.</p> <h2>NOTES</h2>
<p>The mileposts (point) vector map columns <i>start_mp</i>, <i>start_off</i>, <i>end_mp</i>, <i>end_off</i> must be of ’double precision’ type. For milepost ordering, it is sufficient to enter increasing numbers into the <i>start_mp</i> column indicating the order along the vector line.</p>
<p>The <i>lidcol</i> and <i>pidcol</i> columns contain the line IDs which relate mileposts and vector line(s) to each other.</p>
<p>When creating a LRS with this module, any existing <i>rstable</i> will be replaced.</p> <h2>EXAMPLE</h2>
<p>This example is written for the Spearfish dataset.</p>
<p>As first step, bus route data are prepared. <br/>
</p>
<pre># break into segments for correct route selection
v.clean roads_net out=busroute_tmp tool=break
# make polyline for easier line selection by coordinate pairs
v.build.polylines busroute_tmp out=busroute_tmp2
# reverse delete: reduce route map to bus route (enter in one line)
v.edit -r busroute_tmp2 tool=delete coords=590273,4927304,\
590346,4927246,590414,4927210,590438,4927096,590468,4926966,\
590491,4926848,590566,4926798,590637,4926753,590701,4926698,\
590830,4926726,590935,4926751,590993,4926830,590972,4926949,\
590948,4927066,590922,4927182,590957,4927251 threshold=5
# vector line needs to be polyline
v.build.polylines busroute_tmp2 out=busroute_tmp3
v.category busroute_tmp3 out=busroute op=add
g.remove -f type=vector name=busroute_tmp,busroute_tmp2,busroute_tmp3
</pre><p>The result can be visualized:
</p><pre>g.region vector=busroute n=n+100 s=s-100 w=w-100 e=e+100
d.mon x0
d.vect roads_net
d.vect busroute col=red width=2
</pre><p>The vector map ’busroute’ needs have an attribute table which contain an integer column <i>lidcol</i> with value be ’22’ for this example (bus route):
</p><pre>v.db.addtable busroute col=&quot;lid integer&quot;
v.db.update busroute col=lid value=22
v.db.select busroute
cat|lid
1|22
</pre><p>A new point map ’busstops’ shall contain mileposts (bus stops) along this line (use <i>thresh</i> to define maximal accepted deviation from this line):
</p><pre># generate points map
echo &quot;590263|4927361
590432|4927120
590505|4926776
590660|4926687
590905|4926742
590972|4926949
591019|4927263&quot; | v.in.ascii out=busstops
d.vect busstops icon=basic/triangle col=blue
d.vect busstops disp=cat lcol=blue
</pre><p>The milepost attributes table needs to be created with specific columns:
</p><pre>v.db.addtable busstops col=&quot;lid integer, start_mp double precision, \
            start_off double precision, end_mp double precision, \
            end_off double precision&quot;
v.db.update busstops col=lid value=22
</pre><p>Since the digitizing order of v.in.ascii above reflects the bus stop order along the route, we can simply copy the category number as milepost order number in column <i>start_mp</i>:
</p><pre>v.db.update busstops col=start_mp qcol=cat
# verify table
v.db.select busstops
cat|lid|start_mp|start_off|end_mp|end_off
1|22|1|||
2|22|2|||
3|22|3|||
4|22|4|||
5|22|5|||
6|22|6|||
7|22|7|||
# visualize with start_mp to check order
d.erase
d.vect roads_net
d.vect busroute col=red width=2
d.vect busstops icon=basic/triangle col=blue
d.vect busstops disp=attr attrcol=start_mp lcol=blue
</pre><p>Offsets (<i>start_off</i>, <i>end_off</i>) can be later used in case the route or mileposts get modified.</p><p>As second step, the linear reference network is created: <br/>
</p>
<pre>v.lrs.create busroute points=busstops out=route_lrs err=lrs_error \
             lidcol=lid pidcol=lid rstable=route_lrs threshold=50
</pre><p>This creates the maps ’route_lrs’ containing the LRS and ’lrs_error’ containing the errors if any. The resulting LRS table and map can be shown:
</p><pre># show LRS table
db.select table=route_lrs
d.vect route_lrs col=blue width=2
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.build.polylines,</i> <i>v.lrs.segment,</i> <i>v.lrs.where,</i> <i>v.lrs.label</i> <i></i></p>
<p><i></i> <i>LRS tutorial,</i> <br/> Introducing the Linear Reference System in GRASS </p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst/MPA Solutions <br/> Documentation update (based on above journal article and available fragments): Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lrs.create source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
