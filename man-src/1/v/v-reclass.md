---
title: "v.reclass(1)"
name: "v-reclass"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-reclass/"
description: "v.reclass – Changes vector category values for an existing vector map according to results of SQL queries or a value in attribute table column."
---

<p><i></i><b>v.reclass</b> - Changes vector category values for an existing vector map according to results of SQL queries or a value in attribute table column.</p> <h2>KEYWORDS</h2>
<p>vector, reclassification, attributes</p> <h2>SYNOPSIS</h2>
<p>v.reclass v.reclass --help v.reclass input=name [layer=string] [type=string[,string,...]] output=name [column=name] [rules=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid</i> <br/> Default: <i>point,line,boundary,centroid</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>The name of the column whose values are to be used as new categories <br/> The source for the new key column must be type integer or string</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Full path to the reclass rule file</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.reclass</i> allows user to create a new vector map based on the reclassification of an existing vector map. It also allows the user to change the <i>key column</i> away from the default of &quot;<b>cat</b>&quot; with the <b>column</b> option.</p>
<p>Rules file may contain on each row either pair: <br/>
</p>
<pre>keyword value
</pre><p>(separated by space) or comment beginning with ’#’ (hash). Definition of new category begins with keyword <i>cat</i> followed by the new category value. Keyword <i>where</i> specifies SQL where condition.</p><h2>NOTES</h2>
<p>No table is created for the reclassed map if the <b>column</b> option is used and the column type is integer (as the result could contain ambiguities). If the <b>column</b> option is used and the column type is string, a new table is created containing the newly generated cat numbers and a single column containing the unique string column values, sorted in alphabetical order.</p>
<p>For dissolving common boundaries, see <i>v.dissolve</i>.</p>
<p>Either the <b>rules</b> or <b>column</b> option must be specified.</p> <h2>EXAMPLES</h2> <h3>Example 1: Reclass by rules</h3>
<pre>v.reclass input=land output=land_u type=boundary rules=land.rcl
</pre>
<p>The rules file contains: <br/>
</p>
<pre># land reclass file
cat 1
where use = ’E13’ and owner = ’Jara Cimrman’
cat 2
where use = ’E14’
</pre>
<p>Produces a new vector area map <i>land_u</i> containing boundaries from <i>land</i> with area category values selected from database by SQL select statement: <br/> select id from tland where use = ’E13’ and owner = ’Jara Cimrman’ changed to category 1; <br/> values selected from database by SQL select statement: <br/> select id from tland where use = ’E14’ changed to category 2.</p> <h3>Example 2: Reclass by attribute column</h3>
<p>(North Carolina sample dataset) <br/>
</p>
<pre>v.reclass in=streams out=streams_by_type column=I_vs_P
v.db.select streams_by_type
cat|I_vs_P
1|intermittent
2|perennial
</pre> <h2>KNOWN ISSUES</h2>
<p>No table is created for reclassed layer if the <b>rules</b> option is used.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.dissolve,</i> <i>v.extract</i> <i></i></p>
<p><i>GRASS SQL interface</i></p> <h2>AUTHORS</h2>
<p>R.L. Glenn, USDA, SCS, NHQ-CGIS <br/> from v.reclass to v.db.reclass and later to v.reclass in 5.7 rewritten by Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.reclass source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
