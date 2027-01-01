---
title: "g.remove(1)"
name: "g-remove"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-remove/"
description: "g.remove – Removes data base element files from the user’s current mapset using the search pattern."
---

<p><i></i><b>g.remove</b> - Removes data base element files from the user’s current mapset using the search pattern.</p> <h2>KEYWORDS</h2>
<p>general, map management, remove</p> <h2>SYNOPSIS</h2>
<p>g.remove g.remove --help g.remove [-irefb] type=datatype[,datatype,...] [name=string[,string,...]] [ignore=string[,string,...]] [pattern=string] [exclude=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Ignore case</dd> 
<dt><b>-r</b></dt> 
<dd>Use basic regular expressions instead of wildcards</dd> 
<dt><b>-e</b></dt> 
<dd>Use extended regular expressions instead of wildcards</dd> 
<dt><b>-f</b></dt> 
<dd>Force removal (required for actual deletion of files)</dd> 
<dt><b>-b</b></dt> 
<dd>Remove base raster maps</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>type</b>=<i>datatype[,</i><i>datatype</i>,...] <b>[required]</b></dt> 
<dd>Data type(s) <br/> Options: <i>raster, raster_3d, vector, label, region, group, all</i> <br/> <b>raster</b>: raster map(s) <br/> <b>raster_3d</b>: 3D raster map(s) <br/> <b>vector</b>: vector map(s) <br/> <b>label</b>: paint label file(s) <br/> <b>region</b>: region definition(s) <br/> <b>group</b>: imagery group(s) <br/> <b>all</b>: all types</dd> 
<dt><b>name</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Name of file(s) to remove</dd> 
<dt><b>ignore</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Name of file(s) to ignore (default: none)</dd> 
<dt><b>pattern</b>=<i>string</i></dt> 
<dd>File name search pattern</dd> 
<dt><b>exclude</b>=<i>string</i></dt> 
<dd>File name exclusion pattern (default: none)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.remove</i> removes data files matching a pattern given by wildcards or POSIX Extended Regular Expressions. If the <b>-f</b> force flag is not given then nothing is removed, instead the list of selected file names is printed to stdout as a preview of the files to be deleted.</p> <h2>EXAMPLES</h2>
<p>Delete map1 and map2 raster maps in the current mapset: <br/>
</p>
<pre>g.remove -f type=raster name=tmp1,tmp2
</pre>
<p>Delete all raster and vector maps starting with &quot;tmp_&quot; in the current mapset: <br/>
</p>
<pre># show matching raster and vector maps but do not delete yet (as verification)
g.remove type=raster,vector pattern=&quot;tmp_*&quot;
# actually delete the matching raster and vector maps
g.remove -f type=raster,vector pattern=&quot;tmp_*&quot;
</pre>
<p>Delete all vector maps starting with &quot;stream_&quot; in the current mapset, but exclude those ending with &quot;_final&quot;: <br/>
</p>
<pre>g.remove -f type=vector pattern=&quot;stream_*&quot; exclude=&quot;*_final&quot;
</pre> <h2>AUTHOR</h2>
<p>Huidae Cho <br/> grass4u@gmail.com</p> <h2>SOURCE CODE</h2>
<p>Available at: g.remove source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
