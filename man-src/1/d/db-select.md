---
title: "db.select(1)"
name: "db-select"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-select/"
description: "db.select – Selects data from attribute table. Performs SQL query statement(s)."
---

<p><i></i><b>db.select</b> - Selects data from attribute table. <br/> Performs SQL query statement(s).</p> <h2>KEYWORDS</h2>
<p>database, attribute table, SQL</p> <h2>SYNOPSIS</h2>
<p>db.select db.select --help db.select [-cdvt] [sql=sql_query] [input=name] [table=name] [driver=name] [database=name] [separator=character] [vertical_separator=character] [null_value=string] [format=name] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Do not include column names in output</dd> 
<dt><b>-d</b></dt> 
<dd>Describe query only (don’t run it)</dd> 
<dt><b>-v</b></dt> 
<dd>Vertical output instead of horizontal [deprecated] <br/> Use format=vertical instead.</dd> 
<dt><b>-t</b></dt> 
<dd>Only test query, do not execute</dd> 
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
<dt><b>sql</b>=<i>sql_query</i></dt> 
<dd>SQL SELECT statement <br/> Example: select * from towns where population &gt; 10000</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of file containing SQL select statement(s) <br/> ’-’ for standard input</dd> 
<dt><b>table</b>=<i>name</i></dt> 
<dd>Name of table to query</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>vertical_separator</b>=<i>character</i></dt> 
<dd>Vertical record separator (requires -v flag [deprecated] or format=vertical) <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value</dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json, vertical</i> <br/> <b>plain</b>: Configurable plain text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>vertical</b>: Plain text vertical output (instead of horizontal)</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.select</i> prints result of selection from database based on SQL statement read from input file or from standard input to standard output. Each individual query has to be written on one single line and different queries have to be written on separate lines.</p> <h2>NOTE</h2>
<p>If parameters for database connection are already set with <i>db.connect</i>, they are taken as default values and do not need to be specified each time. Output will be displayed to standard output or can be directed to a file (option <b>output</b>).</p> <h2>EXAMPLES</h2> <h3>Basic usage</h3>
<pre>db.select sql=&quot;select * from roads&quot;
</pre>
<p>or <br/>
</p>
<pre>echo &quot;select * from roads&quot; | db.select input=-
</pre>
<p>or <br/>
</p>
<pre>db.select input=file.sql
</pre>
<p>or <br/>
</p>
<pre>cat file.sql | db.select input=-
</pre>
<p>Select all from table roads: <br/>
</p>
<pre>db.select -c driver=odbc database=mydb table=hospitals \
          input=file.sql output=result.csv
</pre>
<p>Select some string attribute, exclude others: <br/>
</p>
<pre>db.select sql=&quot;SELECT * FROM archsites WHERE str1 &lt;&gt; ’No Name’&quot;
</pre>
<p>Select some string attribute with ZERO length: <br/>
</p>
<pre>db.select sql=&quot;SELECT * FROM archsites WHERE str1 IS NULL&quot;
</pre>
<p>Select coordinates from PostGIS table: <br/>
</p>
<pre>db.select sql=&quot;SELECT x(geo),y(geo) FROM localizzazione&quot;
</pre> <h3>Execute multiple SQL statements</h3>
<pre>cat file.sql
SELECT * FROM busstopsall WHERE cat = 1
SELECT cat FROM busstopsall WHERE cat &gt; 4 AND cat &lt; 8
db.select input=file.sql
</pre> <h3>Count number of cases falling into same position</h3>
<p>When multiple observation have the spatial coordinates, they can still be counted (if needed, coordinates can be uploaded to the attribute table by <i>v.to.db</i>: <br/>
</p>
<pre>db.select sql=&quot;SELECT long,lat,site_id,department,obs,COUNT(long) as count_cases \
               FROM diseases GROUP BY long,lat&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.describe,</i> <i>db.drivers,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>db.login,</i> <i>db.tables</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original author unknown (probably CERL) <br/> Modifications by Radim Blazek, ITC-Irst, Trento, Italy <br/> Support for multiple statements by Martin Landa, Czech Technical University in Prague</p> <h2>SOURCE CODE</h2>
<p>Available at: db.select source code (history)</p>
<p>Latest change: Saturday Dec 27 00:12:20 2025 in commit: 2a7fe23c50574a096f599cd43436ae45178bf96d</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
