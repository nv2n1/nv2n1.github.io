---
title: "v.support(1)"
name: "v-support"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-support/"
description: "v.support – Updates vector map metadata."
---

<p><i></i><b>v.support</b> - Updates vector map metadata.</p> <h2>KEYWORDS</h2>
<p>vector, metadata</p> <h2>SYNOPSIS</h2>
<p>v.support v.support --help v.support [-rh] map=name [organization=phrase] [date=datestring] [person=phrase] [map_name=phrase] [map_date=datestring] [scale=integer] [zone=integer] [threshold=float] [comment=phrase] [cmdhist=command] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Replace comment instead of appending it</dd> 
<dt><b>-h</b></dt> 
<dd>Replace command line instead of appending it</dd> 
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
<dt><b>organization</b>=<i>phrase</i></dt> 
<dd>Organization where vector map was created</dd> 
<dt><b>date</b>=<i>datestring</i></dt> 
<dd>Date of vector map digitization (e.g., &quot;15 Mar 2007&quot;)</dd> 
<dt><b>person</b>=<i>phrase</i></dt> 
<dd>Person who created vector map</dd> 
<dt><b>map_name</b>=<i>phrase</i></dt> 
<dd>Vector map title</dd> 
<dt><b>map_date</b>=<i>datestring</i></dt> 
<dd>Date when the source map was originally produced</dd> 
<dt><b>scale</b>=<i>integer</i></dt> 
<dd>Vector map scale number (e.g., 24000)</dd> 
<dt><b>zone</b>=<i>integer</i></dt> 
<dd>Vector map projection zone</dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Vector map digitizing threshold number (e.g., 0.5)</dd> 
<dt><b>comment</b>=<i>phrase</i></dt> 
<dd>Text to append to the comment line of the map’s metadata file</dd> 
<dt><b>cmdhist</b>=<i>command</i></dt> 
<dd>Command line to store into vector map history file (used for vector scripts)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.support</i> is used to set/update vector map metadata. While GRASS typically generates these metadata entries automatically, <i>v.support</i> allows users to manually edit them when necessary.</p> <h2>EXAMPLE</h2>
<pre># update scale to 1:24000
v.support myvectmap scale=24000
# update organization
v.support myvectmap organization=&quot;OSGeo labs&quot;
v.info myvectmap
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.build,</i> <i>v.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Neteler, Trento</p> <h2>SOURCE CODE</h2>
<p>Available at: v.support source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
