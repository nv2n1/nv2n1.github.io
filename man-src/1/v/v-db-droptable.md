---
title: "v.db.droptable(1)"
name: "v-db-droptable"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-droptable/"
description: "v.db.droptable – Removes existing attribute table of a vector map."
---

<p><i></i><b>v.db.droptable</b> - Removes existing attribute table of a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database</p> <h2>SYNOPSIS</h2>
<p>v.db.droptable v.db.droptable --help v.db.droptable [-f] map=name [table=name] [layer=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Force removal (required for actual deletion of table)</dd> 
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
<dt><b>table</b>=<i>name</i></dt> 
<dd>Table name (default: vector map name)</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.droptable</i> removes an existing attribute table from a given vector map linked at given layer. If the <b>-f</b> force flag is not given then nothing is removed.</p> <h2>NOTES</h2>
<p><i>v.db.droptable</i> is a front-end to <i>db.execute</i> to allow easier usage.</p>
<p>The existing database connection(s) can be verified with <i>v.db.connect</i>.</p> <h2>EXAMPLE</h2>
<p>Removing attribute table connected to layer 1: <br/>
</p>
<pre>g.copy vect=roadsmajor,myroads
v.db.droptable myroads
v.db.droptable myroads -f
v.db.connect -p myroads
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>db.execute,</i> <i>v.db.addtable,</i> <i>v.db.connect,</i> <i>v.db.dropcolumn,</i> <i>v.db.select,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.droptable source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
