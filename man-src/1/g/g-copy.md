---
title: "g.copy(1)"
name: "g-copy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-copy/"
description: "g.copy – Creates copies of maps and other elements Copies available data files in the current mapset search path to the user’s current mapset."
---

<p><i></i><b>g.copy</b> - Creates copies of maps and other elements <br/> Copies available data files in the current mapset search path to the user’s current mapset.</p> <h2>KEYWORDS</h2>
<p>general, map management, copy</p> <h2>SYNOPSIS</h2>
<p>g.copy g.copy --help g.copy [raster=from,to] [raster_3d=from,to] [vector=from,to] [label=from,to] [region=from,to] [group=from,to] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>raster</b>=<i>from,to</i></dt> 
<dd>raster map(s) to be copied</dd> 
<dt><b>raster_3d</b>=<i>from,to</i></dt> 
<dd>3D raster map(s) to be copied</dd> 
<dt><b>vector</b>=<i>from,to</i></dt> 
<dd>vector map(s) to be copied</dd> 
<dt><b>label</b>=<i>from,to</i></dt> 
<dd>paint label file(s) to be copied</dd> 
<dt><b>region</b>=<i>from,to</i></dt> 
<dd>region definition(s) to be copied</dd> 
<dt><b>group</b>=<i>from,to</i></dt> 
<dd>imagery group(s) to be copied</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>g.copy</i> module creates a copy of existing raster maps, vector maps, or other elements. The copy is always created in the current mapset. The source data can be in the current mapset, in an explicitly specified mapset, or in a mapset which is in the current mapset search path (typically the PERMANENT mapset).</p>
<p>The maps and other elements to copy are specified in pairs <b>from</b>,<b>to</b> according to their types. Although typically only one map is copied in one module call, multiple pairs can be provided for each type and multiple types can be provided at the same time.</p> <h3>Relation to mapsets</h3>
<p>A user may access data stored under the other mapsets listed in their mapset search path. However, the user may only modify data stored under their own current mapset. <i>g.copy</i> allows the user to copy existing data files <b>from</b> other mapsets <b>to</b> the user’s current mapset (g.mapset -p). The files to be copied must exist in the user’s current mapset search path (g.mapsets -p) and project; output is sent to the relevant data element directory(ies) under the user’s current mapset.</p> <h3>Behavior on error</h3>
<p>Errors typically occur when a map or other element does not exist, <b>from</b> and <b>to</b> are the same, <b>to</b> element already exists and overwriting (e.g., by <b>--overwrite</b>) is not enabled, or the <b>to</b> element has an illegal name. When only one map or other element is requested to be copied and the copying is not possible or fails, an error is reported.</p>
<p>If multiple maps or other elements are copied in one command, <i>g.copy</i> attempts to copy as much as possible even when problems occur with one of the elements. In that case, copying of the element causing problems is skipped, and <i>g.copy</i> proceeds with copying the remaining elements. If nothing can be copied or an error occurred during one of the copy operations, an error message is reported after other possible copy operations were performed.</p> <h2>EXAMPLES</h2>
<p>If the user wished to copy the existing raster file <i>soils</i> to a file called <i>soils.ph</i> and to copy an existing vector map <i>roads</i> to a file called <i>rds.old</i>, the user could type: <br/>
</p>
<pre>g.copy raster=soils,soils.ph
g.copy vector=roads,rds.old
# or even combined:
g.copy raster=soils,soils.ph vector=roads,rds.old
</pre>
<p>Data files can also be specified by their mapsets. For example, the below command copies the raster map named <i>soils</i> from the mapset <i>wilson</i> to a new file called <i>soils</i> to be placed under the user’s current mapset: <br/>
</p>
<pre>g.copy raster=soils@wilson,soils
</pre>
<p>If no mapset name is specified, <i>g.copy</i> searches for the named <b>from</b> map in each of the mapset directories listed in the user’s current mapset search path in the order in which mapsets are listed there (see <i>g.mapsets</i>).</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.access,</i> <i>g.list,</i> <i>g.mapsets,</i> <i>g.remove,</i> <i>g.rename</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.copy source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
