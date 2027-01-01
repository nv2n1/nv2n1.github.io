---
title: "db.out.ogr(1)"
name: "db-out-ogr"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-out-ogr/"
description: "db.out.ogr – Exports attribute tables into various formats."
---

<p><i></i><b>db.out.ogr</b> - Exports attribute tables into various formats.</p> <h2>KEYWORDS</h2>
<p>database, export, output, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.out.ogr db.out.ogr --help db.out.ogr input=name output=name [layer=string] format=string [table=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>GRASS table name <br/> Or data source for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output table file name or DB connection string</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Table format <br/> Options: <i>CSV, DBF, GML, MySQL, PostgreSQL, SQLite</i> <br/> Default: <i>CSV</i></dd> 
<dt><b>table</b>=<i>name</i></dt> 
<dd>Name for output table (default: input name)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.out.ogr</i> exports GRASS attribute tables into various formats as supported by the OGR driver on the local system (CSV, DBF, PostgreSQL, SQLite, MySQL, ODBC, etc.).</p>
<p>The <i>output</i> parameter is used to define the output file name (if the path is not defined, the module will attempt to write to the current directory). In case of a database connection as output, the connection string has to be specified.</p>
<p>The <i>layer</i> parameter is needed if the attribute table to be exported is linked as non-default layer to a vector map.</p> <h2>EXAMPLES</h2> <h3>Export of GRASS attribute table to a CSV table file (default format)</h3>
<pre>db.out.ogr input=precip_30ynormals output=precip_30ynormals.csv
</pre> <h3>Export of a GRASS attribute table to a DBF table</h3>
<pre>db.out.ogr input=precip_30ynormals output=precip_30ynormals.dbf format=DBF
</pre> <h3>Export of GRASS attribute table into a PostgreSQL table</h3>
<pre>db.out.ogr input=precip_30ynormals \
           output=&quot;PG:host=localhost dbname=meteo user=neteler&quot; \
           format=PostgreSQL
# verify
echo &quot;SELECT * FROM precip_30ynormals&quot; | psql meteo
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.tables</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler <br/> Converted to Python by Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: db.out.ogr source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
