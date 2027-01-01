---
title: "t.connect(1)"
name: "t-connect"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-connect/"
description: "t.connect – Prints/sets general temporal GIS database connection for current mapset."
---

<p><i></i><b>t.connect</b> - Prints/sets general temporal GIS database connection for current mapset.</p> <h2>KEYWORDS</h2>
<p>temporal, settings, metadata</p> <h2>SYNOPSIS</h2>
<p>t.connect t.connect --help t.connect [-pcdg] [driver=name] [database=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print current connection parameters and exit</dd> 
<dt><b>-c</b></dt> 
<dd>Check connection parameters, set if uninitialized, and exit</dd> 
<dt><b>-d</b></dt> 
<dd>Set from default settings and exit <br/> Overwrite current settings if initialized</dd> 
<dt><b>-g</b></dt> 
<dd>Print current connection parameter in shell style and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>driver</b>=<i>name</i></dt> 
<dd>Name of database driver <br/> Options: <i>sqlite, pg</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/tgis/sqlite.db</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.connect</i> allows the user to set the temporal database connection. The default setting is that the temporal database of type <i>sqlite3</i> is located in the current mapset directory.</p>
<p>The <b>-p</b> flag will display the current temporal database connection parameters.</p>
<p>The <b>-pg</b> flag will display the current temporal database connection parameters using shell style.</p>
<p>The <b>-c</b> flag will silently check if the temporal database connection parameters have been set, and if not will set them to use GRASS’s default values.</p> <h2>NOTES</h2>
<p>Setting the connection with <i>t.connect</i> will not test the connection for validity. Hence a database connection will not be established.</p>
<p>The connection values are stored in the mapset’s VAR file. The <b>-d</b> flag will set the default TGIS connection parameters. A SQLite database &quot;tgis/sqlite.db&quot; will be created in the current mapset directory. It will be located in the &quot;tgis&quot; sub-directory to not interfere with the <i>sqlite3</i> database used for vector attribute storage.</p>
<p>In case you have tens of thousands of maps to register in the temporal database or you need concurrent read and write access in the temporal database, consider to use a PostgreSQL connection instead.</p>
<p>Be aware that you have to set the PostgreSQL connection explicitly in every mapset that should store temporal information in the temporal database.</p>
<p>PostgreSQL and SQLite databases can not be mixed in a project.</p> <h2>EXAMPLES</h2> <h3>SQLite</h3>
<p>The SQLite database is created automatically when used the first time. <br/>
</p>
<pre># use single quotes here
t.connect driver=sqlite database=’$GISDBASE/$LOCATION_NAME/PERMANENT/tgis/sqlite.db’
t.connect -p
t.info -s
</pre> <h3>PostgreSQL</h3>
<p>When using a PostgreSQL database, the user will need to specify the TGIS database connection for each mapset. <br/>
</p>
<pre>t.connect driver=pg database=&quot;dbname=grass_test user=soeren password=abcdefgh&quot;
t.connect -p
t.info -s
</pre> <h2>AUTHOR</h2>
<p>Soeren Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.connect source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
