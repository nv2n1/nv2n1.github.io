---
title: "v.db.droprow(1)"
name: "v-db-droprow"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-droprow/"
description: "v.db.droprow – Removes a vector feature from a vector map through attribute selection."
---

<p><i></i><b>v.db.droprow</b> - Removes a vector feature from a vector map through attribute selection.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>v.db.droprow v.db.droprow --help v.db.droprow input=name [layer=string] where=sql_query output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>where</b>=<i>sql_query</i> <b>[required]</b></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.droprow</i> removes vector object(s) (point, line, area, face etc.) from a vector map through attribute selection in the table connected to the given vector map. It automatically checks the connection for the specified layer.</p> <h2>NOTES</h2>
<p>v.db.droprow is a front-end to <i>v.extract</i> (reverse selection) to allow easier usage. The existing database connection(s) can be verified with <i>v.db.connect</i>.</p> <h2>EXAMPLES</h2>
<p>Dropping all vector points without elevation attribute (North Carolina data set): <br/>
</p>
<pre>g.region raster=elevation -p
v.random output=rand5k_elev n=5000
v.db.addtable map=rand5k_elev column=&quot;elevation double precision&quot;
v.what.rast vect=rand5k_elev rast=elevation column=elevation
# verify absence of some elevation attributes (&quot;number of NULL attributes&quot;):
v.univar rand5k_elev type=point column=elevation
# Remove all vector points lacking elevation attribute
v.db.droprow rand5k_elev output=rand5k_elev_filt where=&quot;elevation IS NULL&quot;
# verify:
v.univar rand5k_elev_filt type=point column=elevation
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.droptable,</i> <i>db.execute,</i> <i>v.db.addcolumn,</i> <i>v.db.addtable,</i> <i>v.db.connect,</i> <i>v.db.dropcolumn,</i> <i>v.db.droptable,</i> <i>v.db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.droprow source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
