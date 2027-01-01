---
title: "r.water.outlet(1)"
name: "r-water-outlet"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-water-outlet/"
description: "r.water.outlet – Creates watershed basins from a drainage direction map."
---

<p><i></i><b>r.water.outlet</b> - Creates watershed basins from a drainage direction map.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, watershed</p> <h2>SYNOPSIS</h2>
<p>r.water.outlet r.water.outlet --help r.water.outlet input=name output=name coordinates=east,north [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input drainage direction map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output watershed basin map</dd> 
<dt><b>coordinates</b>=<i>east,north</i> <b>[required]</b></dt> 
<dd>Coordinates of outlet point</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.water.outlet</i> generates a watershed basin from a drainage direction map and a set of coordinates representing the outlet point of the watershed.</p>
<p>Input drainage direction map indicates the &quot;aspect&quot; for each cell. Multiplying positive values by 45 will give the direction in degrees that the surface runoff will travel from that cell. The value -1 indicates that the cell is a depression area. Other negative values indicate that surface runoff is leaving the boundaries of the current geographic region. The absolute value of these negative cells indicates the direction of flow. This raster map is generated from <i>r.watershed</i>.</p>
<p>Output raster map values of one (1) indicate the watershed basin. Values of zero (0) are not in the watershed basin.</p> <h2>NOTES</h2>
<p>In the context of this program, a watershed basin is the region upstream of an outlet point. Thus, if the user chooses an outlet point on a hill slope, the resulting map will be a thin sliver of land representing the overland slope uphill of the point.</p> <h2>EXAMPLE</h2>
<p>A watershed in the North Carolina sample dataset region: <br/>
</p>
<pre>g.region raster=elev_lid792_1m -p
# the watershed outlet position should be placed on a stream (from
# accumulation map):
r.watershed elev_lid792_1m threshold=5000 accumulation=accum_5K drainage=draindir_5K basin=basin_5K
r.water.outlet input=draindir_5K output=basin_A30 coordinates=638740.423248,220271.519225
d.mon wx0
d.rast map=accum_5K
d.rast map=basin_A30
# overlay with transparency
r.colors map=basin_A30 color=grey
d.his h=accum_5K i=basin_A30
# report outlet size in ha
r.report map=basin_A30 units=h
</pre>
<p><i>Figure: Watershed draped over flow accumulation</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.wateroutlet.lessmem (addon),</i> <i>d.where,</i> <i>r.basins.fill,</i> <i>r.watershed,</i> <i>r.topidx</i> <i></i></p> <h2>AUTHOR</h2>
<p>Charles Ehlschlaeger, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.water.outlet source code (history)</p>
<p>Latest change: Tuesday Jul 01 10:05:22 2025 in commit: 041dfcd0bde6bac18b7065ee697e80f0e5620073</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
