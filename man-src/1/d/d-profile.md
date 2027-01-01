---
title: "d.profile(1)"
name: "d-profile"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-profile/"
description: "d.profile – Plots profile of a transect."
---

<p><i></i><b>d.profile</b> - Plots profile of a transect.</p> <h2>KEYWORDS</h2>
<p>display, profile, raster, plot</p> <h2>SYNOPSIS</h2>
<p>d.profile d.profile --help d.profile [-r] map=name coordinates=east,north[,east,north,...] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Use map’s range recorded range</dd> 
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
<dd>Raster map to be profiled</dd> 
<dt><b>coordinates</b>=<i>east,north[,</i><i>east,north</i>,...] <b>[required]</b></dt> 
<dd>Profile coordinate pairs</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.profile</i> displays the profile for a specified transect.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.where,</i> <i>r.profile,</i> <i>r.transect,</i> <i>wxGUI profile tool</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements This program has been completely re-written for 7.0. It bears no relation to the interactive d.profile module in previous versions.</p> <h2>SOURCE CODE</h2>
<p>Available at: d.profile source code (history)</p>
<p>Latest change: Thursday May 08 14:17:52 2025 in commit: 3caa352f78f86a51ca463a6f1ba7ffe3db9771df</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
