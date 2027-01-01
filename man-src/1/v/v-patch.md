---
title: "v.patch(1)"
name: "v-patch"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-patch/"
description: "v.patch – Creates a new vector map by combining other vector maps."
---

<p><i></i><b>v.patch</b> - Creates a new vector map by combining other vector maps.</p> <h2>KEYWORDS</h2>
<p>vector, geometry, level1</p> <h2>SYNOPSIS</h2>
<p>v.patch v.patch --help v.patch [-nzeab] input=name[,name,...] output=name [bbox=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Do not expect input with topology <br/> Applicable when input is points without topology</dd> 
<dt><b>-z</b></dt> 
<dd>Expect z coordinate even when not using topology <br/> Applicable when input is points with z coordinate but without topology</dd> 
<dt><b>-e</b></dt> 
<dd>Copy also attribute table <br/> Only the table of layer 1 is currently supported</dd> 
<dt><b>-a</b></dt> 
<dd>Append files to existing file (overwriting existing files must be activated)</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input vector map(s) <br/> Or data source(s) for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>bbox</b>=<i>name</i></dt> 
<dd>Name for output vector map where bounding boxes of input vector maps are written to</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.patch</i> allows the user to combine any number of vector maps together to create one composite vector map. If the table structures are identical, attributes are transferred to the new table.</p> <h2>NOTES</h2>
<p>Any vectors that are duplicated among the maps being patched together (e.g., border lines) will have to be edited or removed after <i>v.patch</i> is run. Such editing can be done automatically using <i>v.clean</i>.</p>
<p>Lines may need to be snapped with <i>v.clean tool=snap,break,rmdupl</i>.</p>
<p>Boundaries may need to be cleaned with <i>v.clean tool=break,rmdupl,rmsa</i> repeatedly until the <i>rmsa</i> tool (Remove small angles at nodes) no longer modifies any boundaries. If vector topology is still not clean, boundaries may also need to be snapped with <i>v.clean tool=snap,break,rmdupl</i>.</p>
<p>When using the <i>-e</i> flag, <i>v.patch</i> shifts category (cat) values in the output so that category numbers from the different input maps do not overlap. This shift is applied to both the category values of the features and the category values in the attribute tables. Hence, there is no need to run <i>v.category</i> and <i>v.db.update</i> beforehand.</p>
<p>When using the <i>-a</i> flag, the user has to make sure that the features in the different maps added to the output map do not have overlapping category numbers, unless identical category numbers reflect identical attributes, otherwise the attributes of the added maps are lost. To avoid this, the user can use <i>v.category</i> <i>option=sum</i> to change category values of some of the maps before patching.</p> <h2>EXAMPLES</h2>
<p>Patch together two maps with mixed feature types: <br/>
</p>
<pre>   v.patch input=geology,streams out=geol_streams
</pre><p>Append one map to another: <br/>
</p>
<pre>   g.copy vect=roads,transport
   v.patch -a input=railroads output=transport --overwrite
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.clean,</i> <i>v.build,</i> <i>v.select,</i> <i>v.overlay</i> <i></i></p> <h2>AUTHORS</h2>
<p>Dave Gerdes, U.S.Army Construction Engineering Research Laboratory <br/> Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.patch source code (history)</p>
<p>Latest change: Thursday Apr 30 17:03:56 2026 in commit: cc53d66feafef232c821b882a6d3b45096fb14a8</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
