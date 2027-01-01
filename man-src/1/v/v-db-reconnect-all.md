---
title: "v.db.reconnect.all(1)"
name: "v-db-reconnect-all"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-reconnect-all/"
description: "v.db.reconnect.all – Reconnects attribute tables for all vector maps from the current mapset to a new database."
---

<p><i></i><b>v.db.reconnect.all</b> - Reconnects attribute tables for all vector maps from the current mapset to a new database.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database, DBF, SQLite</p> <h2>SYNOPSIS</h2>
<p>v.db.reconnect.all v.db.reconnect.all --help v.db.reconnect.all [-cd] [old_database=name] [old_schema=name] [new_driver=string] [new_database=name] [new_schema=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Copy attribute tables to the target database if not exist</dd> 
<dt><b>-d</b></dt> 
<dd>Delete attribute tables from the source database</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>old_database</b>=<i>name</i></dt> 
<dd>Name of source database</dd> 
<dt><b>old_schema</b>=<i>name</i></dt> 
<dd>Name of source database schema <br/> Do not use this option if schemas are not supported by driver/database server</dd> 
<dt><b>new_driver</b>=<i>string</i></dt> 
<dd>Name for target driver</dd> 
<dt><b>new_database</b>=<i>name</i></dt> 
<dd>Name for target database</dd> 
<dt><b>new_schema</b>=<i>name</i></dt> 
<dd>Name for target database schema <br/> Do not use this option if schemas are not supported by driver/database server</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.reconnect.all</i> changes database connection of all layers of all vector maps in the current mapset from the source (<b>old_database</b>) to the target (<b>new_database</b>) database. If a link does not match the <b>old_database</b> it is left untouched.</p>
<p>If no new database is given, the default datase of the mapset is used as printed by db.connect -g. If no old database is given, all layers without a link in the new database will be liniked to the new database. If an old database is given, only links in the old database will be changed.</p>
<p>Optionally attribute tables in <b>new_database</b> can be created if not exist by <b>-c</b> flag. In this case <i>v.db.reconnect.all</i> also tries to create an index on key column (usually &quot;cat&quot; column).</p> <h2>NOTES</h2>
<p>The value of the <b>old_database</b> option needs to be the exact string which appears as the fourth field printed by v.db.connect -g. <br/>
</p>
<pre>v.db.connect -g map=census
1/census|census|cat|/home/user/grassdata/nc_spm_base/PERMANENT/dbf/|dbf
</pre>
<p><i>v.db.reconnect.all</i> respect also variables to be substituted. In the example above, database /home/user/grassdata/nc_spm_base/PERMANENT/dbf/ can be also defined as ’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’ (see examples).</p>
<p>Attribute tables from <b>old_database</b> are after reconnecting left untouched. <i>v.db.reconnect.all</i> deletes those tables automatically only when <b>-d</b> flag is given.</p>
<p>Also note that <i>v.db.reconnect.all</i> doesn’t change default database driver or database (db.connect -p). Default database connection settings for newly created attribute data can be defined by <i>db.connect</i>.</p> <h2>EXAMPLES</h2>
<p>In the examples below are assumed, that attribute tables are linked to the vector maps through DBF database driver.</p> <h3>Reconnect DBF attribute tables to SQLite database</h3>
<p>Reconnect DBF attribute tables linked to the vector maps in the current mapset to SQLite database: <br/>
</p>
<pre>v.db.reconnect.all old_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’ \
 new_driver=sqlite new_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
</pre>
<p>If attribute table doesn’t exist in the target database (<b>new_database</b>) then the module prints an error message.</p> <h3>Convert DBF attribute tables to SQLite database</h3>
<p>For coping DBF tables to SQLite database and reconnecting them for all vector maps in the current mapset must be defined also <b>-c</b> flag. <br/>
</p>
<pre>v.db.reconnect.all -c old_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’ \
 new_driver=sqlite new_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db’
</pre>
<p>or alternatively <br/>
</p>
<pre># set default connection (sqlite)
db.connect -d
# verify default connection
db.connect -g
# reconnect
v.db.reconnect.all -c old_database=’$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/’
</pre>
<p>To automatically remove original DBF attribute tables after reconnecting the vector maps use <b>-d</b> flag. Note that attribute tables will be deleted <i>permanently</i> from the source database. This option should be used very carefully!</p> <h3>Convert GRASS 6 vector map to GRASS 7 including attribute transfer from DBF to SQLite</h3>
<p>To become usable in GRASS 7, all vector maps in a mapset need to be updated: <br/>
</p>
<pre># first rebuild topology for all vector maps
v.build.all
# set new default db connection (to SQLite default)
db.connect -d
# copy attribute tables from old DB to new SQLite DB, delete old tables in DBF format
v.db.reconnect.all -cd
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.db.connect,</i> <i>db.connect,</i> <i>db.copy,</i> <i>db.createdb,</i> <i>db.droptable</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek <br/> Major update by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.reconnect.all source code (history)</p>
<p>Latest change: Wednesday Nov 12 08:25:04 2025 in commit: 631d74bc6dbc09177e9c50eaf5debf9b107f7401</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
