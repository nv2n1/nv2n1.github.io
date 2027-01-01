---
title: "r.surf.area(1)"
name: "r-surf-area"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-surf-area/"
description: "r.surf.area – Prints estimation of surface area for raster map."
---

<p><i></i><b>r.surf.area</b> - Prints estimation of surface area for raster map.</p> <h2>KEYWORDS</h2>
<p>raster, surface, statistics, area estimation</p> <h2>SYNOPSIS</h2>
<p>r.surf.area r.surf.area --help r.surf.area map=name [vscale=float] [units=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>vscale</b>=<i>float</i></dt> 
<dd>Vertical scale <br/> Default: <i>1.0</i></dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Output units <br/> Default: square map units <br/> Options: <i>miles, feet, meters, kilometers, acres, hectares</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.surf.area</i> calculates area of regular 3D triangulated points (centers of cells) in current region by adding areas of triangles. Therefore, area of a flat surface will be reported as (rows + cols -1) * (area of cell) less than area of flat region due to a half row and half column missing around the perimeter.</p> <h2>NOTES</h2>
<p>This calculation is heavily dependent on data resolution (think of it as a fractal shoreline problem, the more resolution the more detail, the more area, etc). This module uses the <b>current region</b> <b>settings</b>, not the resolution of the raster map. This is especially important for surfaces with NULL values and highly irregular edges. The module does not [currently] attempt to correct for the error introduced by this <i>edge effect</i>.</p>
<p>This version actually calculates area twice for each triangle pair, keeping a running minimum and maximum area depending on the direction of the diagonal used.</p>
<p>Reported totals are:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>&quot;Plan&quot; area of NULL values within the current GRASS region</dd> 
<dt><b>2</b></dt> 
<dd>&quot;Plan&quot; area within calculation region (rows-1 * cols-1 * cellarea)</dd> 
<dt><b>3</b></dt> 
<dd>Average of the minimum and maximum calculated 3d triangle area within this region</dd> 
<dt><b>4</b></dt> 
<dd>&quot;Plan&quot; area within current computational region (rows * cols * cellarea)</dd> 
<dt><b>5</b></dt> 
<dd>Scaling of calculated area to current region</dd>
</dl>
<p><i>r.surf.area</i> works best when the surface being evaluated extends to the edges of the current region and the cell resolution is small. Surfaces which are especially long and thin and have highly irregular boundaries will tend to have underestimated surface areas. Setting a high cell resolution (small area) will greatly reduce this impact, but will cause longer processing times.</p> <h2>EXAMPLES</h2>
<pre>g.region -p raster=elevation
r.surf.area map=elevation units=hectares
Null value area ignored in calculation: 0.000000
Plan area used in calculation: 20221.510000
Surface area calculation(low, high, avg):
        20294.310421 20320.936368 20307.623395
Current region plan area: 20250.000000
Estimated region Surface Area: 20336.234719
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.surf.idw,</i> <i>r.surf.fractal,</i> <i>r.surf.gauss,</i> <i>r.volume,</i> <i>r.slope.aspect,</i> <i>v.to.rast</i> <i></i></p> <h2>AUTHOR</h2>
<p>Bill Brown, USACERL December 21, 1994 <br/> Modified for floating point rasters and NULL values by Eric G. Miller (October 17, 2000) <br/> Updated for GRASS 7, and units option by Martin Landa, Czech Technical University in Prague, Czech Republic (October 2011)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.surf.area source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
