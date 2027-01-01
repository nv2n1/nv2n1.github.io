---
title: "v.db.join(1)"
name: "v-db-join"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-join/"
description: "v.db.join – Joins a database table to a vector map table."
---

<p><i></i><b>v.db.join</b> - Joins a database table to a vector map table.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>v.db.join v.db.join --help v.db.join map=name [layer=string] column=name other_table=name other_column=name [subset_columns=name[,name,...]] [exclude_columns=name[,name,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of vector map <br/> Vector map to which to join other table</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Layer where to join <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Identifier column (e.g.: cat) in the vector table to be used for join</dd> 
<dt><b>other_table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Other table name</dd> 
<dt><b>other_column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Identifier column (e.g.: id) in the other table used for join</dd> 
<dt><b>subset_columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Subset of columns from the other table</dd> 
<dt><b>exclude_columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Columns to exclude from the other table</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.join</i> joins the content of another table into the connected attribute table of a vector map.</p> <h2>NOTES</h2>
<p><i>v.db.join</i> is a front-end to <i>db.execute</i> to allow easier usage. The vector attribute table must be stored in a SQL database (SQLite, PostgreSQL, MySQL, ODBC, ...). The DBF backend is not supported. Tables can be imported with <i>db.in.ogr</i>.</p>
<p>The vector map-database connection(s) can be verified with <i>v.db.connect</i>.</p> <h2>EXAMPLES</h2>
<p>Exercise to join North Carolina geological classes from a CSV table to the &quot;geology&quot; map of the North Carolina sample dataset (requires download of legend CSV file nc_geology.csv from External data for NC sample dataset): <br/>
</p>
<pre># check original map attributes
v.db.select geology column=GEO_NAME,SHAPE_area
# import of CSV table
db.in.ogr input=nc_geology.csv output=nc_geology
# work on copy of geology map in current mapset
g.copy vector=geology,mygeology
# check column names of vector map attributes
v.info -c mygeology
# check column names of legend table
db.describe -c nc_geology
# join table using key columns (map: &quot;GEO_NAME&quot;; table: &quot;geol_id&quot;)
v.db.join map=mygeology column=GEO_NAME other_table=nc_geology other_column=geol_id
# verify result (here abbreviated)
v.db.select mygeology | head -3
cat|onemap_pro|PERIMETER|GEOL250_|GEOL250_ID|GEO_NAME|SHAPE_area|SHAPE_len|geol_id|longname|comment
1|963738.75|4083.97998|2|1|Zml|963738.608571|4083.979839|Zml|Metagraywacke|Interlayered with metaconglomerate, ...
2|22189124|26628.261719|3|2|Zmf|22189123.2296|26628.261112|Zmf|Metafelsite|Light-colored porphyritic extrusive rock
...
</pre> <h3>Soil map table join</h3>
<p>Joining the soil type explanations from table <i>soils_legend</i> into the Spearfish soils map (download legend): <br/>
</p>
<pre>g.copy vect=soils,mysoils
# import legend table
db.in.ogr soils_legend.csv out=soils_legend
# get join column names
v.info -c mysoils
db.describe -c soils_legend
# look at original table
v.db.select mysoils
cat|label
1|Aab
2|Ba
3|Bb
4|BcB
5|BcC
...
# look at legend
db.select table=soils_legend
db.select table=soils_legend | head -7
id|shortname|longname
0|no data|no data
0|AaB|Alice fine sandy loam, 0 to 6
0|Ba|Barnum silt loam
0|Bb|Barnum silt loam, channeled
0|BcB|Boneek silt loam, 2 to 6
0|BcC|Boneek silt loam, 6 to 9
...
# join soils_legend into mysoils attribute table
v.db.join mysoils col=label other_table=soils_legend ocol=shortname
# verification of join
v.db.select mysoils
cat|label|id|shortname|longname
1|Aab|||
2|Ba|2|Ba|Barnum silt loam
3|Bb|3|Bb|Barnum silt loam, channeled
4|BcB|4|BcB|Boneek silt loam, 2 to 6
5|BcC|5|BcC|Boneek silt loam, 6 to 9
...
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.execute,</i> <i>db.in.ogr,</i> <i>db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.join source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
