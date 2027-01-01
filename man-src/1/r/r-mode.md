---
title: "r.mode(1)"
name: "r-mode"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-mode/"
description: "r.mode – Finds the mode of values in a cover map within areas assigned the same category value in a user-specified base map."
---

<p><i></i><b>r.mode</b> - Finds the mode of values in a cover map within areas assigned the same category value in a user-specified base map.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, algebra</p> <h2>SYNOPSIS</h2>
<p>r.mode r.mode --help r.mode base=string cover=string output=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>base</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Base map to be reclassified</dd> 
<dt><b>cover</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Coverage map</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.mode</i> calculates the most frequently occurring value (i. e., mode) of data contained in a <i>cover</i> raster map layer for areas assigned the same category value in the user-specified <i>base</i> raster map layer. These modes are stored in the new <i>output</i> map layer.</p>
<p>The <i>output</i> map is actually a <i>reclass</i> of the <i>base</i> map.</p>
<p>The <b>base</b> parameter defines an existing raster map layer in the user’s current mapset search path. For each group of cells assigned the same category value in the <i>base</i> map, the mode of the values assigned these cells in the <i>cover</i> map will be computed.</p>
<p>The <b>cover</b> parameter defines an existing raster map layer containing the values to be used to compute the mode within each category of the <i>base</i> map.</p> <h2>NOTES</h2>
<p>The user should use the results of <i>r.mode</i> with care. Since this utility assigns a value to each cell which is based on global information (i.e., information at spatial locations other than just the location of the cell itself), the resultant map layer is only valid if the geographic region and mask settings are the same as they were at the time that the result map was created.</p>
<p>Results are affected by the current region settings and mask.</p> <h2>EXAMPLE</h2>
<p>Mode of K-factor (erosion) for Spearfish fields: <br/>
</p>
<pre>g.region raster=fields -p
r.mode base=fields cover=soils.Kfactor output=K.by.farm.mode
r.univar K.by.farm.mode
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.category,</i> <i>r.clump,</i> <i>r.describe,</i> <i>r.mapcalc,</i> <i>r.mfilter,</i> <i>r.neighbors,</i> <i>r.reclass,</i> <i>r.stats,</i> <i>r.statistics,</i> <i>r.univar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.mode source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
