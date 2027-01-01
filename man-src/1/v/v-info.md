---
title: "v.info(1)"
name: "v-info"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-info/"
description: "v.info – Outputs basic information about a vector map."
---

<p><i></i><b>v.info</b> - Outputs basic information about a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, metadata, topology, extent, history, attribute columns, level1</p> <h2>SYNOPSIS</h2>
<p>v.info v.info --help v.info [-chegt] map=name [layer=string] [format=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Print attribute table columns instead of info <br/> Column names and types are printed for the specified layer if it has an attribute table database connection</dd> 
<dt><b>-h</b></dt> 
<dd>Print data history instead of info</dd> 
<dt><b>-e</b></dt> 
<dd>Print only metadata info</dd> 
<dt><b>-g</b></dt> 
<dd>Print only region info</dd> 
<dt><b>-t</b></dt> 
<dd>Print only topology info</dd> 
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
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json, csv</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>csv</b>: CSV (Comma Separated Values)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.info</i> reports some basic information (metadata) about a user-specified vector map and its topology status.</p>
<p>If topology info is not available (i.e., vector map cannot be opened on level 2), vector map extends and number of features need to be counted on the fly which may take some time.</p>
<p>Note that the flag <b>-c</b> only works when the vector map is connected to one or several attribute table(s). This connection can be shown or set with <i>v.db.connect</i>.</p> <h2>EXAMPLE</h2> <h3>Basic metadata information</h3>
<pre>v.info map=geology
 +----------------------------------------------------------------------------+
 | Name:            geology                                                   |
 | Mapset:          PERMANENT                                                 |
 | Project:         nc_spm_08                                                 |
 | Database:        /home/martin/grassdata                                    |
 | Title:           North Carolina geology map (polygon map)                  |
 | Map scale:       1:1                                                       |
 | Map format:      native                                                    |
 | Name of creator: helena                                                    |
 | Organization:    NC OneMap                                                 |
 | Source date:     Mon Nov  6 15:48:53 2006                                  |
 |----------------------------------------------------------------------------|
 |   Type of map: vector (level: 2)                                           |
 |                                                                            |
 |   Number of points:       0               Number of centroids:  1832       |
 |   Number of lines:        0               Number of boundaries: 3649       |
 |   Number of areas:        1832            Number of islands:    907        |
 |                                                                            |
 |   Map is 3D:              No                                               |
 |   Number of dblinks:      1                                                |
 |                                                                            |
 |   Projection: Lambert Conformal Conic                                      |
 |                                                                            |
 |               N:   318117.43741634    S:    10875.82723209                 |
 |               E:   930172.31282271    W:   123971.19498978                 |
 |                                                                            |
 |   Digitization threshold: 0                                                |
 |   Comment:                                                                 |
 |                                                                            |
 +----------------------------------------------------------------------------+
</pre> <h3>Map history</h3>
<pre>v.info -h map=geology
COMMAND: v.in.ogr input=&quot;geol.shp&quot; output=&quot;geology&quot; min_area=0.0001 snap=-1
GISDBASE: /bigdata/grassdata05
LOCATION: ncfromfile MAPSET: PERMANENT USER: helena DATE: Mon Nov  6 15:48:53 2006
---------------------------------------------------------------------------------
1832 input polygons
total area: 1.276093e+11 (1832 areas)
overlapping area: 0.000000e+00 (0 areas)
area without category: 0.000000e+00 (0 areas)
---------------------------------------------------------------------------------
</pre>
<p>Note that while &quot;project&quot; is used by <i>v.info</i> elsewhere, history output uses the legacy term &quot;location&quot; because &quot;LOCATION&quot; is currently a part of the native vector format.</p> <h3>Attribute columns for given layer</h3>
<pre>v.info -c map=geology
Displaying column types/names for database connection of layer &lt;1&gt;:
INTEGER|cat
DOUBLE PRECISION|onemap_pro
DOUBLE PRECISION|PERIMETER
INTEGER|GEOL250_
INTEGER|GEOL250_ID
CHARACTER|GEO_NAME
DOUBLE PRECISION|SHAPE_area
DOUBLE PRECISION|SHAPE_len
</pre> <h3>Basic metadata information in shell script style</h3>
<pre>v.info -get map=geology
name=geology
mapset=PERMANENT
project=nc_spm_08
database=/home/martin/grassdata
title=North Carolina geology map (polygon map)
scale=1:1
format=native
creator=helena
organization=NC OneMap
source_date=Mon Nov  6 15:48:53 2006
level=2
map3d=0
num_dblinks=1
projection=Lambert Conformal Conic
digitization_threshold=0.000000
comment=
north=318117.43741634
south=10875.82723209
east=930172.31282271
west=123971.19498978
top=0.000000
bottom=0.000000
nodes=4556
points=0
lines=0
boundaries=3649
centroids=1832
areas=1832
islands=907
primitives=5481
</pre><pre>v.info -g map=geology
north=318117.43741634
south=10875.82723209
east=930172.31282271
west=123971.19498978
top=0.000000
bottom=0.000000
</pre> <h3>Output in JSON format</h3>
<pre>{
    &quot;name&quot;: &quot;geology&quot;,
    &quot;mapset&quot;: &quot;PERMANENT&quot;,
    &quot;project&quot;: &quot;nc_spm_08_grass7&quot;,
    &quot;database&quot;: &quot;\/grassdata&quot;,
    &quot;title&quot;: &quot;North Carolina geology map (polygon map)&quot;,
    &quot;scale&quot;: 1,
    &quot;creator&quot;: &quot;helena&quot;,
    &quot;organization&quot;: &quot;NC OneMap&quot;,
    &quot;source_date&quot;: &quot;Mon Nov  6 15:48:53 2006&quot;,
    &quot;timestamp&quot;: null,
    &quot;format&quot;: &quot;native&quot;,
    &quot;level&quot;: 2,
    &quot;num_dblinks&quot;: 1,
    &quot;attribute_layer_number&quot;: 1,
    &quot;attribute_layer_name&quot;: &quot;geology&quot;,
    &quot;attribute_database&quot;: &quot;\/grassdata\/nc_spm_08_grass7\/PERMANENT\/sqlite\/sqlite.db&quot;,
    &quot;attribute_database_driver&quot;: &quot;sqlite&quot;,
    &quot;attribute_table&quot;: &quot;geology&quot;,
    &quot;attribute_primary_key&quot;: &quot;cat&quot;,
    &quot;projection&quot;: &quot;Lambert Conformal Conic&quot;,
    &quot;digitization_threshold&quot;: 0,
    &quot;comment&quot;: &quot;&quot;,
    &quot;north&quot;: 318117.43741634465,
    &quot;south&quot;: 10875.827232091688,
    &quot;east&quot;: 930172.31282271142,
    &quot;west&quot;: 123971.19498978264,
    &quot;top&quot;: 0,
    &quot;bottom&quot;: 0,
    &quot;nodes&quot;: 2724,
    &quot;points&quot;: 0,
    &quot;lines&quot;: 0,
    &quot;boundaries&quot;: 3649,
    &quot;centroids&quot;: 1832,
    &quot;areas&quot;: 1832,
    &quot;islands&quot;: 907,
    &quot;primitives&quot;: 5481,
    &quot;map3d&quot;: false
}
</pre> <h2>PYTHON</h2>
<p>See <i>Python</i> <i>Scripting Library</i> for more info.</p>
<p>Note: The Python tab in the <i>wxGUI</i> can be used for entering the following code:</p>

<pre>import grass.script as gcore
gcore.vector_columns(’geology’)   # for `v.info -c`
gcore.vector_info_topo(’geology’) # for `v.info shell=topo`
</pre><p>Here is an example of how the JSON output format can be used to integrate Grass with other python libraries easily.
</p><pre>import grass.script as gs
import pandas as pd
# Run v.info command
busstops = gs.run_command(&quot;v.info&quot;, map=&quot;busstopsall&quot;, format=&quot;json&quot;)
# Load data into dataframe
df = pd.DataFrame([busstops])
# Display the DataFrame
print(df)
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.info,</i> <i>r3.info,</i> <i>t.info,</i> <i>v.db.connect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original author CERL <br/> Updated to GRASS 6 by Radim Blazek, ITC-Irst, Trento, Italy <br/> Level 1 support by Markus Metz <br/> Updated to GRASS 7 by Martin Landa, CTU in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.info source code (history)</p>
<p>Latest change: Tuesday Jan 13 08:42:22 2026 in commit: 80d95ef5610e685bc119c1243021ab4d5c415bca</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
