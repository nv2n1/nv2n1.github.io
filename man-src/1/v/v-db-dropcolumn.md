---
title: "v.db.dropcolumn(1)"
name: "v-db-dropcolumn"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-dropcolumn/"
description: "v.db.dropcolumn – Drops a column from the attribute table connected to a given vector map."
---

<p><i></i><b>v.db.dropcolumn</b> - Drops a column from the attribute table connected to a given vector map.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>v.db.dropcolumn v.db.dropcolumn --help v.db.dropcolumn map=name [layer=string] columns=name[,name,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of attribute column(s) to drop</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.dropcolumn</i> drops a column from the attribute table connected to a given vector map. It automatically checks the connection for the specified layer. <i>v.db.dropcolumn</i> omits to delete the ’cat’ column which is relevant to keep the connection between vector map and table.</p> <h2>NOTES</h2>
<p><i>v.db.dropcolumn</i> is a front-end to <i>db.execute</i> to allow easier usage.</p>
<p>The existing database connection(s) can be verified with <i>v.db.connect</i>.</p> <h2>EXAMPLES</h2>
<p>Dropping a column: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.info -c myroads
v.db.dropcolumn myroads column=SHAPE_LEN
v.info -c myroads
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.dropcolumn,</i> <i>db.execute,</i> <i>v.db.addcolumn,</i> <i>v.db.connect,</i> <i>v.db.droptable,</i> <i>v.db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.dropcolumn source code (history)</p>
<p>Latest change: Monday Feb 10 14:42:02 2025 in commit: 5fe1b99fd164594d032568b67f0543be3bd67766</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
