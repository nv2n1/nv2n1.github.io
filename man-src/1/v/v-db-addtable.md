---
title: "v.db.addtable(1)"
name: "v-db-addtable"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-addtable/"
description: "v.db.addtable – Creates and connects a new attribute table to a given layer of an existing vector map."
---

<p><i></i><b>v.db.addtable</b> - Creates and connects a new attribute table to a given layer of an existing vector map.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>v.db.addtable v.db.addtable --help v.db.addtable map=name [table=string] [layer=integer] [key=name] [columns=name type[,name type,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>table</b>=<i>string</i></dt> 
<dd>Name of new attribute table (default: vector map name)</dd> 
<dt><b>layer</b>=<i>integer</i></dt> 
<dd>Layer number where to add new attribute table <br/> Default: <i>1</i></dd> 
<dt><b>key</b>=<i>name</i></dt> 
<dd>Name of key column <br/> Must refer to an integer column <br/> Default: <i>cat</i></dd> 
<dt><b>columns</b>=<i>name type[,</i><i>name type</i>,...]</dt> 
<dd>Name and type of the new column(s) (’name type [,name type, ...]’) <br/> Types depend on database backend, but all support VARCHAR(), INT, DOUBLE PRECISION and DATE. Example: ’label varchar(250), value integer’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.addtable</i> creates and adds a new attribute table to a given vector map. It links the table to the specified layer of the vector map. If the vector map is not yet linked to any table, new a database link is established based on the MAPSET database settings (see <i>db.connect</i>).</p> <h2>NOTES</h2>
<p><i>v.db.addtable</i> is a front-end to <i>db.execute</i> to allow easier usage.</p>
<p><i>v.db.addtable</i> will only insert category values into the table for those features which actually have a category value in the relevant layer. The user can add category values automatically by using <i>v.category</i> or manually with <i>wxGUI vector digitizer</i> before running v.db.addtable. Or one can run v.db.addtable first and then use either a combinatino of <i>v.category</i> + <i>v.to.db</i> or <i>wxGUI vector digitizer</i> to add the relevant lines to the table.</p>
<p>The supported types of columns depend on the database backend. However, all backends should support VARCHAR, INT, DOUBLE PRECISION and DATE.</p>
<p>The existing database connection(s) can be verified with <i>v.db.connect</i>.</p> <h2>EXAMPLE</h2>
<p>Adding a new attribute table with a single column to default layer 1: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.db.addtable myroads columns=&quot;slope double precision&quot;
v.db.connect -p myroads
v.info -c myroads
</pre>
<p>Adding a new attribute table with two columns to layer 2: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.db.addtable myroads columns=&quot;slope double precision, roadname varchar(15)&quot; layer=2
v.db.connect -p myroads
v.info -c myroads
v.info -c myroads layer=2
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.droptable,</i> <i>db.execute,</i> <i>v.db.connect,</i> <i>v.db.dropcolumn,</i> <i>v.db.droptable,</i> <i>v.db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.addtable source code (history)</p>
<p>Latest change: Monday Aug 11 18:59:23 2025 in commit: edc87a4920570efe1d80b06033a435fc2f419d8f</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
