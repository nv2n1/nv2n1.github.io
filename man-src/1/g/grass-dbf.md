---
title: "grass-dbf(1)"
name: "grass-dbf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass-dbf/"
description: "grass-dbf"
---

<h2>DBF DATABASE DRIVER</h2>
<p>The DBF driver is a file based attribute table driver.</p> <h2>Defining the DBF driver</h2>
<p>The DBF driver is a file based driver, in theory no user interaction is required. However, if the settings should be set back from a different driver to the DBF driver, the following step is required: <br/>
</p>
<pre># keep single quotes:
db.connect driver=dbf database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’
db.connect -p
</pre>
<p>The dbf/ subdirectory in the mapset must exist or must be created by the user.</p> <h2>Creating a DBF table</h2>
<p>DBF tables are created by GRASS when generating a vector map with attributes and having defined the DBF as attribute driver.</p>
<p>If a DBF table has to be created manually, db.execute can be used or a spreadsheet application. Also db.copy is sometimes useful as well as db.in.ogr to import external tables.</p> <h2>Supported SQL commands by DBF driver</h2>
<pre>  ALTER TABLE table ADD [COLUMN] columndef
  ALTER TABLE table DROP COLUMN colname
  CREATE TABLE table ( columndefs )
  DROP TABLE table
  SELECT columns FROM table
  SELECT columns FROM table WHERE condition
  SELECT columns FROM table ORDER BY column
  DELETE FROM table
  DELETE FROM table WHERE condition
  INSERT INTO table VALUES (value1[,value2,...])
  INSERT INTO table ( column1[,column2,...] ) VALUES (value1[,value2,...])
  UPDATE table SET assignment1[,assignment2,...]
  UPDATE table SET assignment1[,assignment2,...] WHERE condition
</pre> <h2>Operators available in conditions</h2>
<pre>  &quot;=&quot;  : equal
  &quot;&lt;&quot;  : smaller than
  &quot;&lt;=&quot; : smaller/equal than
  &quot;&gt;&quot;  : larger than
  &quot;&gt;=&quot; : larger/equal than
  &quot;&lt;&gt;&quot; : not equal
  &quot;~&quot;  : Substring matching  (non-standard SQL)
  &quot;%&quot;  : Substring matching  (limited functionality)
</pre>
<p>Arithmetic expressions using constants and field values are allowed in condition clauses and in the RHS of assignments. <br/> Usual precedence rules and bracketing (using ’(’ and ’)’) are supported. <br/> Type conversion is performed if necessary (experimental).</p>
<p>Conditions allow boolean expressions using the AND, OR and NOT operators, with the usual precedence rules.</p>
<p>NULLs can be tested by ’colname IS NULL’ in conditions. The negation is ’colname NOT NULL’.</p>
<p>Sorting: Empty fields in a character column are sorted to the end.</p> <h2>LIMITATIONS OF THE DBF DRIVER</h2>
<p>The DBF driver supports only a <b>few SQL statements</b> since the DBF tables are intended for simple table storage. DBF column names are limited to 10 characters (as defined in the DBF specifications). For example,</p> <ul> <li>aggregate functions (sum, count, min, max,...) are <b>not</b> supported in SELECT clauses;</li> <li>mathematic functions (sin, cos, exp, log,...) are <b>not</b> supported in expressions;</li> <li>SQL query with IN are <b>not</b> supported.</li>
</ul> <h2>ERROR MESSAGES</h2>
<p>An error message such as: <br/>
</p>
<pre>DBMI-DBF driver error:
SQL parser error: syntax error, unexpected NAME processing ’IN’..
</pre>
<p>indicates that an unsupported SQL statement (here, ’IN’) was used. The only solution is to switch the DBMI backend to a real SQL engine (SQLite, PostgreSQL, MySQL etc.). See SQL support in GRASS.</p>
<p>An error message such as: <br/>
</p>
<pre>DBMI-DBF driver error:
SQL parser error: syntax error, unexpected DESC, expecting NAME processing ’DESC’
</pre><p>indicates that a column name corresponds to a reserved SQL word (here: ’DESC’). A different column name should be used. If this happens during import with <i>v.in.ogr</i>, the <i>cnames</i> parameter can be used to assign different column names on the fly.</p><h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>SQL support in GRASS</i> <br/> DBF Specifications (Shapelib) </p> <h2>SOURCE CODE</h2>
<p>Available at: DBF DATABASE DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:02 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
