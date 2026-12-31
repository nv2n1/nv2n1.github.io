---
title: "grass-sqlite(1)"
name: "grass-sqlite"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass-sqlite/"
description: "grass-sqlite"
---

<h2>SQLite DATABASE DRIVER</h2>
<p>The SQLite driver is the default DBMI backend.</p> <h2>Creating a SQLite database</h2>
<p>GRASS is automatically creating the SQLite database if it is not yet existing when the first table is created in the SQLite database. It is sufficient to define the connection (see next step).</p> <h2>Connecting GRASS to SQLite</h2>
<p>The database name ’sqlite.db’ is at user’s choice. Also the file storage location can be freely chosen. If the database does not exist, it will be automatically created when database content is created: <br/>
</p>
<pre># example for storing DB in mapset directory (keep single quotes):
db.connect driver=sqlite database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
db.connect -p
</pre> <h2>Supported SQL commands</h2>
<p>All SQL commands supported by SQLite (for limitations, see SQLite help page: SQL As Understood By SQLite and Unsupported SQL).</p> <h2>Operators available in conditions</h2>
<p>All SQL operators supported by SQLite.</p> <h2>Browsing table data in DB</h2>
<p>A convenient SQLite front-end is sqlitebrowser. To open a DB file stored within the current mapset, the following way is suggested (corresponds to above database connection): <br/>
</p>
<pre># fetch GRASS variables as shell environment variables:
eval `g.gisenv`
# use double quotes:
sqlitebrowser &quot;$GISDBASE/$LOCATION_NAME/$MAPSET&quot;/sqlite/sqlite.db
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.execute,</i> <i>db.select</i> <i></i> <br/> <i></i> <i>SQL support in GRASS</i> <i></i> <br/> <i></i> <i>SQLite web site,</i> <i>SQLite manual,</i> <i>sqlite - Management Tools</i> <i></i></p> <h2>SOURCE CODE</h2>
<p>Available at: SQLite DATABASE DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:02 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
