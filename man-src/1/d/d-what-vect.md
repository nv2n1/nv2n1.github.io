---
title: "d.what.vect(1)"
name: "d-what-vect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-what-vect/"
description: "d.what.vect – Allows the user to interactively query vector map layers at user-selected locations."
---

<p><i></i><b>d.what.vect</b> - Allows the user to interactively query vector map layers at user-selected locations.</p> <h2>KEYWORDS</h2>
<p>display, vector</p> <h2>SYNOPSIS</h2>
<p>d.what.vect d.what.vect --help d.what.vect map=name[,name,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input vector map(s) <br/> Or data source(s) for direct OGR access</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.what.vect</i> outputs the category value(s) associated with user-specified location(s) in user-specified vector map layer(s). The active monitor can be selected with <i>d.mon</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.what.rast,</i> <i>d.redraw,</i> <i>d.erase,</i> <i>d.rast,</i> <i>d.vect,</i> <i>d.mon</i> <i></i></p> <h2>AUTHOR</h2>
<p>Anna Petrasova, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: d.what.vect source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
