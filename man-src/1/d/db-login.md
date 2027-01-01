---
title: "db.login(1)"
name: "db-login"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db-login/"
description: "db.login – Sets user/password for DB driver/database."
---

<p><i></i><b>db.login</b> - Sets user/password for DB driver/database.</p> <h2>KEYWORDS</h2>
<p>database, connection settings</p> <h2>SYNOPSIS</h2>
<p>db.login db.login --help db.login [-p] driver=name database=name [user=string] [password=string] [host=string] [port=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print connection settings and exit</dd> 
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
<dt><b>driver</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of database driver <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>database</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of database <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>user</b>=<i>string</i></dt> 
<dd>Username</dd> 
<dt><b>password</b>=<i>string</i></dt> 
<dd>Password</dd> 
<dt><b>host</b>=<i>string</i></dt> 
<dd>Hostname <br/> Relevant only for pg and mysql driver</dd> 
<dt><b>port</b>=<i>string</i></dt> 
<dd>Port <br/> Relevant only for pg and mysql driver</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>db.login</i> sets login parameters such an user name and optionally also a password, a hostname or a port for the connection to the selected <b>database</b> through the DB <b>driver</b>.</p> <h2>NOTE</h2>
<p>Options <b>host</b> and <b>port</b> are related to only SQL database backends like PostgreSQL, MySQL or ODBC.</p>
<p>Note that the passwords are stored in a hidden, <i>unencrypted</i> file in the user account, specifically</p> <ul> <li>in the ’home’ directory, i.e. $HOME/.grass8/dblogin (Unix-like systems)</li> <li>%APPDATA%\Roaming\GRASS8\dblogin (MS-Windows)</li>
</ul><p>Only the file owner can access this file.</p><h2>EXAMPLES</h2>
<p>Only username specified (assuming locally accessible PostgreSQL DB without password): <br/>
</p>
<pre>db.login driver=pg database=mydb
</pre>
<p>Username, password and hostname specified (note that the command lines history will store the password in this way): <br/>
</p>
<pre>db.login driver=pg database=mydb user=bacava password=secret host=db.example.com
</pre>
<p>Username and empty password specified: <br/>
</p>
<pre>db.login driver=pg database=mydb user=bacava password=&quot;&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.test,</i> <i>db.tables</i> <i></i></p>
<p>SQL support in GRASS</p> <h2>AUTHOR</h2>
<p>Radim Blazek <br/> Support for hostname and port by Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic (GRASS 7.1)</p> <h2>SOURCE CODE</h2>
<p>Available at: db.login source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Database index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
