---
title: "r.colors.stddev(1)"
name: "r-colors-stddev"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-colors-stddev/"
description: "r.colors.stddev – Sets color rules based on stddev from a raster map’s mean value."
---

<p><i></i><b>r.colors.stddev</b> - Sets color rules based on stddev from a raster map’s mean value.</p> <h2>KEYWORDS</h2>
<p>raster, color table</p> <h2>SYNOPSIS</h2>
<p>r.colors.stddev r.colors.stddev --help r.colors.stddev [-bz] map=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Color using standard deviation bands</dd> 
<dt><b>-z</b></dt> 
<dd>Force center at zero</dd> 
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
<dd>Name of raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.colors.stddev</i> set raster map color rules based on standard deviations from a map’s mean value, either as a continuous color gradient or in color bands per standard deviation (S.D.) from the mean.</p>
<p>With the color band option values less that 1 S.D. from the mean are colored green, within 1-2 S.D. are colored yellow, within 2-3 S.D. are colored red, and beyond 3 S.D. are colored black.</p>
<p>For a differences map there is an option to lock the center of the color table at zero. Values more than two S.D. below the mean will be colored blue; values below the mean but less than 2 S.D. away will transition to white, and above the mean the colors will similarly transition to full red at +2 S.D.</p> <h2>EXAMPLE</h2>
<p>North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=elevation -p
r.colors.stddev elevation
</pre><p><i>Figure: Standard deviations from mean elevation</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.colors,</i> <i>r.univar,</i> <i>v.colors</i> <i></i></p> <h2>AUTHOR</h2>
<p>Hamish Bowman, <i>Dunedin, New Zealand</i></p> <h2>SOURCE CODE</h2>
<p>Available at: r.colors.stddev source code (history)</p>
<p>Latest change: Monday May 19 11:52:48 2025 in commit: 01f1bb44b9df33803e83b9e3c52a28102000f6d8</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
