---
title: "db.in.ogr(1)"
name: "db-in-ogr"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-in-ogr/"
description: "db.in.ogr – Imports attribute tables in various formats."
---

<p><i></i><b>db.in.ogr</b> - Imports attribute tables in various formats.</p> <h2>KEYWORDS</h2>
<p>database, import, attribute table</p> <h2>SYNOPSIS</h2>
<p>db.in.ogr db.in.ogr --help db.in.ogr input=name [gdal_config=string] [gdal_doo=string] [db_table=name] [output=name] [key=string] [encoding=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Table file to be imported or DB connection string</dd> 
<dt><b>gdal_config</b>=<i>string</i></dt> 
<dd>GDAL configuration options <br/> Comma-separated list of key=value pairs</dd> 
<dt><b>gdal_doo</b>=<i>string</i></dt> 
<dd>GDAL dataset open options <br/> Comma-separated list of key=value pairs</dd> 
<dt><b>db_table</b>=<i>name</i></dt> 
<dd>Name of table from given DB to be imported</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output table</dd> 
<dt><b>key</b>=<i>string</i></dt> 
<dd>Name for auto-generated unique key column</dd> 
<dt><b>encoding</b>=<i>string</i></dt> 
<dd>Encoding value for attribute data</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.in.ogr</i> imports attribute tables in various formats as supported by the OGR library on the local system (DBF, CSV, PostgreSQL, SQLite, MySQL, ODBC, etc.). Optionally a unique <b>key</b> (ID) column can be added to the table.</p> <h2>EXAMPLES</h2> <h3>Import CSV file</h3>
<p>Limited type recognition can be done for Integer, Real, String, Date, Time and DateTime columns through a descriptive file with same name as the CSV file, but .csvt extension (see details here). <br/>
</p>
<pre># NOTE: create koeppen_gridcode.csvt first for automated type recognition
db.in.ogr input=koeppen_gridcode.csv output=koeppen_gridcode gdal_doo=&quot;AUTODETECT_TYPE=YES&quot;
db.describe koeppen_gridcode -c
db.select table=koeppen_gridcode
</pre> <h3>Import DBF table</h3>
<p>Import of a DBF table with additional unique key column (e.g., needed for <i>v.in.db</i>). <br/>
</p>
<pre>db.in.ogr input=/path/to/mydata.dbf output=census_raleigh key=myid
db.describe -c census_raleigh
</pre> <h3>Import of a SQLite table</h3>
<pre>db.in.ogr input=/path/to/sqlite.db db_table=census_raleigh output=census_raleigh
</pre> <h3>Import of a PostgreSQL table</h3>
<pre># HINT: if the database contains spatial tables, but you want to import a non-spatial
table, set the environmental variable PG_LIST_ALL_TABLES to YES before importing
db.in.ogr input=&quot;PG:host=localhost dbname=ecad user=neteler&quot; \
          db_table=ecad_verona_tmean output=ecad_verona_tmean
db.select table=ecad_verona_tmean
db.describe -c ecad_verona_tmean
</pre> <h3>Import XLS file</h3>
<p>To force reading headers, define environmental variable OGR_XLS_HEADERS=’FORCE’. Parameter <b>db_table</b> refers to the list within XLS file. <br/>
</p>
<pre>export OGR_XLS_HEADERS=’FORCE’
db.in.ogr input=address.xls db_table=address_data
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.select,</i> <i>v.in.ogr,</i> <i>v.in.db</i> <i></i></p>
<p>GRASS SQL interface</p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: db.in.ogr source code (history)</p>
<p>Latest change: Tuesday May 20 22:51:55 2025 in commit: 6f8ee15f43b0425f1bee79306540f3221004d255</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
