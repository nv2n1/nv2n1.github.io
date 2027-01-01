---
title: "v.db.addcolumn(1)"
name: "v-db-addcolumn"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-addcolumn/"
description: "v.db.addcolumn – Adds one or more columns to the attribute table connected to a given vector map."
---

<p><i></i><b>v.db.addcolumn</b> - Adds one or more columns to the attribute table connected to a given vector map.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>v.db.addcolumn v.db.addcolumn --help v.db.addcolumn map=name [layer=string] columns=name type[,name type,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Layer number where to add column(s) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>columns</b>=<i>name type[,</i><i>name type</i>,...] <b>[required]</b></dt> 
<dd>Name and type of the new column(s) (’name type [,name type, ...]’) <br/> Types depend on database backend, but all support VARCHAR(), INT, DOUBLE PRECISION and DATE. Example: ’label varchar(250), value integer’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.addcolumn</i> adds one or more column(s) to the attribute table connected to a given vector map. It automatically checks the connection for the specified layer.</p> <h2>NOTES</h2>
<p><i>v.db.addcolumn</i> is a front-end to <i>db.execute</i> to allow easier usage. The supported types of columns depend on the database backend. However, all backends should support VARCHAR, INT, DOUBLE PRECISION and DATE.</p>
<p>The existing database connection(s) can be verified with <i>v.db.connect</i>.</p> <h2>EXAMPLES</h2>
<p>Adding a single column: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.db.addcolumn myroads columns=&quot;slope double precision&quot;
v.info -c myroads
</pre>
<p>Adding two columns: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.db.addcolumn myroads columns=&quot;slope double precision,myname varchar(15)&quot;
v.info -c myroads
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.execute,</i> <i>v.db.addtable,</i> <i>v.db.connect,</i> <i>v.db.dropcolumn,</i> <i>v.db.droptable,</i> <i>v.db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Moritz Lennert (mlennert@club.worldonline.be)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.addcolumn source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
