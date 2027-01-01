---
title: "db.execute(1)"
name: "db-execute"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-execute/"
description: "db.execute – Executes any SQL statement. For SELECT statements use ’db.select’."
---

<p><i></i><b>db.execute</b> - Executes any SQL statement. <br/> For SELECT statements use ’db.select’.</p> <h2>KEYWORDS</h2>
<p>database, attribute table, SQL</p> <h2>SYNOPSIS</h2>
<p>db.execute db.execute --help db.execute [-i] [sql=sql_query] [input=name] [driver=name] [database=name] [schema=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Ignore SQL errors and continue</dd> 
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
<dd>SQL statement <br/> Example: update rybniky set kapri = ’hodne’ where kapri = ’malo’</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of file containing SQL statement(s) <br/> ’-’ for standard input</dd> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>schema</b>=<i>name</i></dt> 
<dd>Database schema <br/> Do not use this option if schemas are not supported by driver/database server</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.execute</i> allows the user to execute SQL statements.</p> <h2>NOTES</h2>
<p><i>db.execute</i> only executes SQL statements and does not return any data. If you need data returned from the database, use <i>db.select</i>.</p>
<p>If parameters for database connection are already set with <i>db.connect</i>, they are taken as default values and do not need to be specified each time.</p>
<p>If you have a large number of SQL commands to process, it is much faster to place all the SQL statements into a text file and use <b>input</b> file parameter than it is to process each statement individually in a loop. If multiple instruction lines are given, each SQL line must end with a semicolon.</p>
<p>Please see the individual <i>GRASS SQL interface</i> for how to create a new database.</p> <h2>EXAMPLES</h2>
<p>Create a new table with columns ’cat’ and ’soiltype’: <br/>
</p>
<pre>db.execute sql=&quot;CREATE TABLE soils (cat integer, soiltype varchar(10))&quot;
</pre>
<p>Create a new table using a file with SQL statements <br/>
</p>
<pre>db.execute driver=odbc database=grassdb input=file.sql
</pre>
<p>Insert new row into attribute table: <br/>
</p>
<pre>db.execute sql=&quot;INSERT INTO mysites (id,name,east,north) values (30,’Ala’,1657340,5072301)&quot;
</pre>
<p>Update attribute entries to new value based on SQL rule: <br/>
</p>
<pre>db.execute sql=&quot;UPDATE roads SET travelcost=5 WHERE cat=1&quot;
</pre>
<p>Update attribute entries to new value based on SQL rule: <br/>
</p>
<pre>db.execute sql=&quot;UPDATE dourokukan SET testc=50 WHERE testc is NULL&quot;
</pre>
<p>Delete selected rows from attribute table: <br/>
</p>
<pre>db.execute sql=&quot;DELETE FROM gsod_stationlist WHERE latitude &lt; -91&quot;
</pre>
<p>Add new column to attribute table: <br/>
</p>
<pre>db.execute sql=&quot;ALTER TABLE roads ADD COLUMN length double&quot;
</pre>
<p>Column type conversion - update new column from existing column (all drivers except for DBF): <br/>
</p>
<pre># ’z_value’ is varchar and ’z’ is double precision:
echo &quot;UPDATE geodetic_pts SET z = CAST(z_value AS numeric)&quot; | db.execute input=-
</pre>
<p>Drop column from attribute table: <br/>
</p>
<pre>db.execute sql=&quot;ALTER TABLE roads DROP COLUMN length&quot;
</pre>
<p>Drop table (not supported by all drivers): <br/>
</p>
<pre>db.execute sql=&quot;DROP TABLE fmacopy&quot;
</pre>
<p>Update attribute with multiple SQL instructions in file (e.g., file.sql, instruction line must end with a semicolon): <br/>
</p>
<pre>UPDATE roads SET travelcost=5 WHERE cat=1;
UPDATE roads SET travelcost=2 WHERE cat=2;
db.execute input=file.sql
</pre>
<p>Join table ’myroads’ to table ’extratab’ based on common ’cat’ column values (not supported by DBF driver): <br/>
</p>
<pre>db.execute sql=&quot;UPDATE extratab SET names=(SELECT label FROM myroads WHERE extratab.cat=myroads.cat)&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.columns,</i> <i>db.describe,</i> <i>db.drivers,</i> <i>db.droptable,</i> <i>db.login,</i> <i>db.select,</i> <i>db.tables,</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>CERL</p> <h2>SOURCE CODE</h2>
<p>Available at: db.execute source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
