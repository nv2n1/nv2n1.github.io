---
title: "v.db.renamecolumn(1)"
name: "v-db-renamecolumn"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-renamecolumn/"
description: "v.db.renamecolumn – Renames a column in the attribute table connected to a given vector map."
---

<p><i></i><b>v.db.renamecolumn</b> - Renames a column in the attribute table connected to a given vector map.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database, rename</p> <h2>SYNOPSIS</h2>
<p>v.db.renamecolumn v.db.renamecolumn --help v.db.renamecolumn map=name [layer=string] column=oldcol,newcol [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>oldcol,newcol</i> <b>[required]</b></dt> 
<dd>Old and new name of the column (old,new)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.renamecolumn</i> renames a column in the attribute table connected to a given vector map. It automatically checks the connection for the specified layer.</p> <h2>NOTES</h2>
<p>If the map table is connected through the DBF or SQLite drivers, the renaming is internally done by adding a new column with new name, transferring the contents of the old column to the new column and dropping the old column. This is needed as DBF or SQLite do not support &quot;ALTER TABLE&quot; command to rename columns. Due to this the renamed column is found as last column of the table, it’s original position cannot be maintained.</p>
<p>The SQLite driver will exit with an error if the column rename involves only a change of case, i.e., upper-to-lowercase, or lower-to-uppercase. The SQLite protocol considers &quot;NAME&quot; and &quot;name&quot; to be identical column names. In cases like these, the user should rename the original column to an intermediary name, then rename the intermediary to the final name.</p> <h2>EXAMPLES</h2>
<p>Renaming a column: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.info -c myroads
v.db.renamecolumn myroads column=ROAD_NAME,roadname
v.info -c myroads
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.execute,</i> <i>v.db.addcolumn,</i> <i>v.db.addtable,</i> <i>v.db.connect,</i> <i>v.db.dropcolumn,</i> <i>v.db.droptable,</i> <i>v.db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.renamecolumn source code (history)</p>
<p>Latest change: Tuesday Jun 24 05:57:51 2025 in commit: 801e552cdaf8ef40f8760dbbcc5a4a5b83b14d40</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
