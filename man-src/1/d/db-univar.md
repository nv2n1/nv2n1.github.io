---
title: "db.univar(1)"
name: "db-univar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-univar/"
description: "db.univar – Calculates univariate statistics on selected table column."
---

<p><i></i><b>db.univar</b> - Calculates univariate statistics on selected table column.</p> <h2>KEYWORDS</h2>
<p>database, statistics, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.univar db.univar --help db.univar [-eg] table=name column=name [database=name] [driver=name] [where=sql_query] [percentile=float[,float,...]] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Extended statistics (quartiles and 90th percentile)</dd> 
<dt><b>-g</b></dt> 
<dd>Print stats in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>table</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute table</dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column on which to calculate statistics (must be numeric)</dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, odbc, ogr, sqlite, pg</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>percentile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Percentile to calculate (requires extended statistics flag) <br/> Options: <i>0-100</i> <br/> Default: <i>90</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json, shell</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>shell</b>: Shell script style for Bash eval</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.univar</i> calculates basic univariate statistics for numeric attributes in a data table. It will calculate minimum, maximum, range, mean, standard deviation, variance, coefficient of variation, quartiles, median, and 90th percentile. It uses <i>db.select</i> to create list values for statistical calculations. <i>NOTES</i> If the database and driver are not specified, the default values set in <i>db.connect</i> will be used.</p> <h2>EXAMPLE</h2>
<p>In this example, random points are sampled from the elevation map (North Carolina sample dataset) and univariate statistics performed: <br/>
</p>
<pre>g.region raster=elevation -p
v.random output=samples n=100
v.db.addtable samples column=&quot;heights double precision&quot;
v.what.rast samples raster=elevation column=heights
v.db.select samples
db.univar samples column=heights
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.db.univar,</i> <i>r.univar,</i> <i>v.univar,</i> <i>db.select,</i> <i>d.vect.thematic</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Barton, Arizona State University</p>
<p>and authors of <i>r.univar.sh</i></p> <h2>SOURCE CODE</h2>
<p>Available at: db.univar source code (history)</p>
<p>Latest change: Saturday Feb 14 00:16:26 2026 in commit: ae1ae67e52b94c5cef185fac50aa33b38a56875f</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
