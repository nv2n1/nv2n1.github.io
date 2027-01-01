---
title: "v.extract(1)"
name: "v-extract"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-extract/"
description: "v.extract – Selects vector features from an existing vector map and creates a new vector map containing only the selected features."
---

<p><i></i><b>v.extract</b> - Selects vector features from an existing vector map and creates a new vector map containing only the selected features.</p> <h2>KEYWORDS</h2>
<p>vector, extract, select, dissolve, random</p> <h2>SYNOPSIS</h2>
<p>v.extract v.extract --help v.extract [-dtr] input=name [layer=string] [type=string[,string,...]] [cats=range] [where=sql_query] output=name [file=name] [random=integer] [new=integer] [dissolve_column=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Dissolve common boundaries (default is no)</dd> 
<dt><b>-t</b></dt> 
<dd>Do not copy attributes (see also ’new’ parameter)</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Types to be extracted <br/> Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face</i> <br/> Default: <i>point,line,boundary,centroid,area,face</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input text file with category numbers/number ranges to be extracted <br/> If ’-’ given reads from standard input</dd> 
<dt><b>random</b>=<i>integer</i></dt> 
<dd>Number of random categories matching vector objects to extract <br/> Number must be smaller than unique cat count in layer</dd> 
<dt><b>new</b>=<i>integer</i></dt> 
<dd>Desired new category value (enter -1 to keep original categories) <br/> If new &gt;= 0, attributes is not copied <br/> Default: <i>-1</i></dd> 
<dt><b>dissolve_column</b>=<i>name</i></dt> 
<dd>Name of attribute column for dissolving areas <br/> Preserves category values</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.extract</i> allows a user to select vector objects from an existing vector map and creates a new map containing only the selected objects. Database tables can be queried with SQL statements, if a connection is established. Dissolving (optional) is based on the output categories. If 2 adjacent areas have the same output category, the boundary is removed.</p>
<p>If <b>cats</b>, <b>file</b>, <b>random</b> or <b>where</b> options are not specified, all features of given type and layer are extracted. Categories are not changed in that case.</p> <h2>NOTES</h2>
<p>Only features with a category number in the selected layer will be extracted. So if you want to extract boundaries (which are usually without category, as that information is normally held in the area’s centroid) you must first use <i>v.category</i> to add them, or use <b>layer=-1</b>.</p> <h2>EXAMPLES</h2>
<p>The examples are intended for the North Carolina sample dataset:</p> <h3>Extract areas by category number with dissolving #1:</h3>
<pre>v.extract -d cats=1,2,3,4 input=soils_wake output=soil_groupa type=area new=0
</pre>
<p>produces a new vector <b>soil_groupa</b>, containing those areas from vector <b>soils</b> which have category numbers <b>1 thru 4</b>; any common boundaries are dissolved, and all areas in the new map will be assigned category number 0.</p> <h3>Extract areas by category number with dissolving #2:</h3>
<pre>v.extract -d cats=1-4 input=soils_wake output=soil_groupa type=area new=-1
</pre>
<p>produces a new vector map <b>soil_groupa</b> containing the areas from vector <b>soils</b> which have categories <b>1 thru 4</b>. Any common boundaries are dissolved, all areas in the new map will retain their original category numbers 1 thru 4, since <b>new</b> was set to -1.</p> <h3>Extract all areas and assign the same category to all:</h3>
<pre>v.extract input=soils_wake output=soil_groupa type=area new=1
</pre>
<p>produces a new vector map <b>soil_groupa</b> containing all areas from <b>soils</b>. No common boundaries are dissolved, all areas of the new map will be assigned category number 1.</p> <h3>Extract vectors with SQL:</h3>
<pre>v.extract input=markveggy.shp output=markveggy.1 new=13 \
  where=&quot;(VEGTYPE = ’Wi’) or (VEGTYPE = ’PS’) or (PRIME_TYPE=’Wi’)&quot;
</pre>
<p>produces a new vector map with category number 13 if the SQL statement is fulfilled.</p> <h3>Extract vector features which have the given field empty:</h3>
<pre>v.extract input=lakes output=lakes_gaps where=&quot;FTYPE is NULL&quot;
</pre> <h3>Extract vector features which have the given field not empty:</h3>
<pre>v.extract input=lakes output=lakes_ftype where=&quot;FTYPE not NULL&quot;
</pre> <h3>Reverse extracting (behaves like selective vector objects deleting):</h3>
<p>Remove meteorological stations from map which are located above 1000m: <br/>
</p>
<pre># check what to delete:
v.db.select precip_30ynormals where=&quot;elev &gt; 1000&quot;
# perform reverse selection
v.extract -r input=precip_30ynormals output=precip_30ynormals_lowland \
  where=&quot;elev &gt; 1000&quot;
# verify
v.db.select precip_30ynormals_lowland
</pre> <h3>Dissolving based on column attributes:</h3>
<pre># check column names:
v.info -c zipcodes_wake
# reclass based on desired column:
v.reclass input=zipcodes_wake output=zipcodes_wake_recl_nam column=ZIPNAME
# verify:
v.info -c zipcodes_wake_recl_nam
v.db.select zipcodes_wake_recl_nam
# dissolve:
v.extract -d input=zipcodes_wake_recl_nam output=zipcodes_wake_regions
</pre>
<p>This produces a new vector map with common boundaries dissolved where the reclassed attributes of adjacent (left/right) areas are identical.</p> <h3>Extract 3 random areas from geology map</h3>
<pre>v.extract input=geology output=random_geology type=area random=3
</pre>
<p>This creates a new map with three random categories matching areas. Note that there may be more than one feature with the same category.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category,</i> <i>v.dissolve,</i> <i>v.reclass,</i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>R.L. Glenn, USDA, SCS, NHQ-CGIS <br/> GRASS 6 port by Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.extract source code (history)</p>
<p>Latest change: Saturday Dec 20 19:53:33 2025 in commit: 271dc5096333a5aeeb3c814b08eddb1011797fc9</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
