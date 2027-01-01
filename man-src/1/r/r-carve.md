---
title: "r.carve(1)"
name: "r-carve"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-carve/"
description: "r.carve – Generates stream channels. Takes vector stream data, transforms it to raster and subtracts depth from the output DEM."
---

<p><i></i><b>r.carve</b> - Generates stream channels. <br/> Takes vector stream data, transforms it to raster and subtracts depth from the output DEM.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology</p> <h2>SYNOPSIS</h2>
<p>r.carve r.carve --help r.carve [-n] raster=name vector=name output=name [points=name] [width=float] [depth=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>No flat areas allowed in flow direction</dd> 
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
<dt><b>raster</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster elevation map</dd> 
<dt><b>vector</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map containing stream(s) <br/> Or data source for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>points</b>=<i>name</i></dt> 
<dd>Name for output vector map for adjusted stream points</dd> 
<dt><b>width</b>=<i>float</i></dt> 
<dd>Stream width (in meters) <br/> Default is raster cell width</dd> 
<dt><b>depth</b>=<i>float</i></dt> 
<dd>Additional stream depth (in meters)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.carve</i> accepts vector stream data as input, transforms them to raster, and subtracts a default-depth + additional-depth from a DEM. If the given width is more than 1 cell, it will carve the stream with the given width. With the <b>-n</b> flag it should eliminate all flat cells within the stream, so when and if the water gets into the stream it will flow. The <i>points</i> option generates x,y,z for points which define the stream with the z-value of the bottom of the carved-in stream. These points can then be combined with contours to interpolate a new DEM with better representation of valleys.</p> <h2>NOTES</h2>
<p><i>r.carve</i> does not create a depressionless DEM because many depressions are in flat areas and not in the streams.</p> <h2>EXAMPLE</h2>
<p>North Carolina sample dataset: <br/>
</p>
<pre># set computational region
g.region raster=elev_lid792_1m -p
# digitize a ditch for the farm pond
echo &quot;L  3 1
 638692.93595422 220198.90026383
 638737.42270627 220149.74706926
 638984.43306379 220148.19158842
 1     1&quot; | v.in.ascii -n input=- output=ditch format=standard
# visualize original data
d.mon wx0
d.rast elev_lid792_1m
d.vect ditch
# carve
r.carve raster=elev_lid792_1m vector=ditch output=carved_dem width=3 depth=0.5
# visualize resulting carved DEM map
d.rast carved_dem
# visualize
r.relief input=elev_lid792_1m output=elev_lid792_1m_shaded
r.relief input=carved_dem output=carved_dem_shaded
d.rast elev_lid792_1m_shaded
d.erase
d.rast carved_dem_shaded
# flow accumulation
r.watershed elevation=elev_lid792_1m accumulation=elev_lid792_1m_accum
r.watershed elevation=carved_dem accumulation=carved_dem_accum
d.rast elev_lid792_1m_accum
d.erase
d.rast carved_dem_accum
# differences
r.mapcalc &quot;accum_diff = elev_lid792_1m_accum - carved_dem_accum&quot;
r.colors accum_diff color=differences
d.erase
d.rast accum_diff
</pre>
<table> <tr> <td><i>Fig: Original 1m LiDAR based DEM with vector streams map on top</i></td> <td> </td> <td><i>Fig: Original 1m LiDAR based DEM shown as shaded terrain</i></td> </tr> <tr> <td><i>Fig: Carved 1m LiDAR based DEM</i></td> <td> </td> <td><i>Fig: Carved 1m LiDAR based DEM shown as shaded terrain</i></td> </tr> <tr> <td><i>Fig: Flow accumulation in original 1m LiDAR based DEM</i></td> <td> </td> <td><i>Fig: Flow accumulation in carved 1m LiDAR based DEM</i></td> </tr>
</table> <h2>KNOWN ISSUES</h2>
<p>The module does not operate yet in latitude-longitude coordinate reference system. It has not been thoroughly tested, so not all options may work properly - but this was the intention.</p> <h2>REFERENCES</h2>
<p>Terrain modeling and Soil Erosion Simulations for Fort Hood and Fort Polk test areas, by Helena Mitasova, Lubos Mitas, William M. Brown, Douglas M. Johnston, GMSL (Report for CERL 1999)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.flow,</i> <i>r.fill.dir,</i> <i>r.watershed</i> <i></i></p> <h2>AUTHORS</h2>
<p>Bill Brown (GMSL) <br/> GRASS 6 update: Brad Douglas</p> <h2>SOURCE CODE</h2>
<p>Available at: r.carve source code (history)</p>
<p>Latest change: Thursday Feb 13 11:55:34 2025 in commit: ffc0b8c9c71c2c78415bb0db0bd9d7daea963353</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
