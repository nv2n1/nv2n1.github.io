---
title: "g.rename(1)"
name: "g-rename"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-rename/"
description: "g.rename – Renames data base element files in the user’s current mapset."
---

<p><i></i><b>g.rename</b> - Renames data base element files in the user’s current mapset.</p> <h2>KEYWORDS</h2>
<p>general, map management, rename</p> <h2>SYNOPSIS</h2>
<p>g.rename g.rename --help g.rename [raster=from,to] [raster_3d=from,to] [vector=from,to] [label=from,to] [region=from,to] [group=from,to] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>raster map(s) to be renamed</dd> 
<dt><b>raster_3d</b>=<i>from,to</i></dt> 
<dd>3D raster map(s) to be renamed</dd> 
<dt><b>vector</b>=<i>from,to</i></dt> 
<dd>vector map(s) to be renamed</dd> 
<dt><b>label</b>=<i>from,to</i></dt> 
<dd>paint label file(s) to be renamed</dd> 
<dt><b>region</b>=<i>from,to</i></dt> 
<dd>region definition(s) to be renamed</dd> 
<dt><b>group</b>=<i>from,to</i></dt> 
<dd>imagery group(s) to be renamed</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.rename</i> allows the user to rename data base element files in the user’s current mapset. The user can specify all necessary information to <i>g.rename</i> on the command line, by specifying: the type of data base element to be renamed (one or more of: <b>raster</b>, <b>raster_3d</b>, <b>vector</b>, <b>icon</b>, <b>labels</b>, <b>region</b>, and <b>group</b>); the specific file element in the current mapset to be renamed (<i>old</i>); and the new name to be assigned to this file element (<i>new</i>) in the current mapset. The file element <i>old</i> is then renamed to <i>new</i>.</p>
<p>Users can also simply type <i>g.rename --help</i> without arguments on the command line, to receive a menu of existing data base element types and files from which to choose for possible renaming: <br/>
</p>
<pre>       raster   raster map(s) to be renamed
    raster_3d   3D raster map(s) to be renamed
       vector   vector map(s) to be renamed
       labels   paint label file(s) to be renamed
       region   region definition(s) to be renamed
        group   imagery group(s) to be renamed
</pre> <h2>NOTES</h2>
<p>If a data base element has support files (e.g., as is commonly the case with raster maps), these support files also are renamed.</p>
<p>If the user attempts to rename a file to itself by setting the <i>new</i> file name equal to the <i>old</i> file name (e.g., <b>g.rename raster=soils,soils</b>), <i>g.rename</i> will not execute the rename, but instead state that no rename is needed. However, <i>g.rename</i> will allow the user to overwrite other existing files in the current mapset by making the <i>new</i> file name that of an already existing file.</p>
<p>For portability reasons, <i>g.rename</i> is ignoring case of names. To change the case of a map name, first rename the map to a name which differs by more than case, then rename it to the intended name.</p> <h2>EXAMPLE</h2>
<pre># rename raster map
g.rename raster=oldrast,newrast
# rename vector map
g.rename vector=oldvect,newvect
# combined renaming
g.rename raster=oldrast,newrast vector=oldvect,newvect
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.copy,</i> <i>g.list,</i> <i>g.remove</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.rename source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
