---
title: "i.group(1)"
name: "i-group"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-group/"
description: "i.group – Creates, edits, and lists groups of imagery data."
---

<p><i></i><b>i.group</b> - Creates, edits, and lists groups of imagery data.</p> <h2>KEYWORDS</h2>
<p>imagery, map management</p> <h2>SYNOPSIS</h2>
<p>i.group i.group --help i.group [-rlsg] group=name [subgroup=name] [input=name[,name,...]] [file=name] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Remove selected files from specified group or subgroup</dd> 
<dt><b>-l</b></dt> 
<dd>List files from specified (sub)group</dd> 
<dt><b>-s</b></dt> 
<dd>List subgroups from specified group</dd> 
<dt><b>-g</b></dt> 
<dd>Print in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of imagery group</dd> 
<dt><b>subgroup</b>=<i>name</i></dt> 
<dd>Name of imagery subgroup</dd> 
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) to include in group</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with one raster map name per line</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.group</i> allows the user to collect raster map layers in an imagery group by assigning them to user-named subgroups or other groups. This enables the user to run analyses on any combination of the raster map layers in a group. The user creates the groups and subgroups and selects the raster map layers that are to reside in them. Imagery analysis programs like <i>g.gui.gcp</i>, <i>i.rectify</i>, <i>i.ortho.photo</i> and others ask the user for the name of an imagery group whose data are to be analyzed. Imagery analysis programs like <i>i.cluster</i> and <i>i.maxlik</i> ask the user for the imagery group and imagery subgroup whose data are to be analyzed.</p> <h2>NOTES</h2>
<p>The <i>i.group</i> options are only available for imagery map layers in the current LOCATION_NAME.</p>
<p>Subgroup names may not contain more than 12 characters.</p> <h3>EXAMPLE</h3>
<p>This example runs in the &quot;landsat&quot; mapset of the North Carolina sample dataset. The following command creates a group and subgroup containing only the visible light bands of Landsat-7: <br/>
</p>
<pre>i.group group=vis_bands subgroup=vis_bands input=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30
</pre> <h2>SEE ALSO</h2>
<p>The GRASS 4 <i></i> <i>Image</i> <i>Processing manual</i></p>
<p><i></i> <i>g.gui.gcp,</i> <i>i.cluster,</i> <i>i.maxlik,</i> <i>i.rectify,</i> <i>i.ortho.photo</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory <br/> Parser support: Bob Covill (Tekmap, Canada)</p> <h2>SOURCE CODE</h2>
<p>Available at: i.group source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
