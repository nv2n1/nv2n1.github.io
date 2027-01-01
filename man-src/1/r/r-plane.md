---
title: "r.plane(1)"
name: "r-plane"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-plane/"
description: "r.plane – Creates raster plane map given dip (inclination), aspect (azimuth) and one point."
---

<p><i></i><b>r.plane</b> - Creates raster plane map given dip (inclination), aspect (azimuth) and one point.</p> <h2>KEYWORDS</h2>
<p>raster, elevation</p> <h2>SYNOPSIS</h2>
<p>r.plane r.plane --help r.plane output=name dip=float azimuth=float easting=float northing=float elevation=float [type=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>dip</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Dip of plane in degrees <br/> Options: <i>-90-90</i> <br/> Default: <i>0.0</i></dd> 
<dt><b>azimuth</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Azimuth of the plane in degrees <br/> Options: <i>0-360</i> <br/> Default: <i>0.0</i></dd> 
<dt><b>easting</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Easting coordinate of a point on the plane</dd> 
<dt><b>northing</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Northing coordinate of a point on the plane</dd> 
<dt><b>elevation</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Elevation coordinate of a point on the plane</dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Type of raster map to be created <br/> Storage type for resultant raster map <br/> Options: <i>CELL, FCELL, DCELL</i> <br/> Default: <i>FCELL</i> <br/> <b>CELL</b>: Integer <br/> <b>FCELL</b>: Single precision floating point <br/> <b>DCELL</b>: Double precision floating point</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.plane</i> creates a tilted plane raster map given user-specified parameters for inclination, azimuth, and the geographic location of a point on the plane. <br/> The angle orientations of the <i>azimuth</i> parameter increase counter-clockwise, i.e., 0 degree = N, 45 degree = NW, 90 degree = W etc.</p>
<p>Increasing values of the <i>dip</i> parameter progressively lower (or dip) the northern half of the plane, and incline the southern half, assuming the <i>azimuth</i> parameter is held constant at 0 degrees.</p> <h2>NOTES</h2>
<p>g.region -c provides the easting and northing coordinates for the center of the current region.</p>
<p><i>CELL</i> (integer) maps take less disk space than <i>FCELL</i>s (floating point), which in turn take up less space than <i>DCELL</i>s (double precision floating point).</p> <h2>EXAMPLE</h2>
<p>A tilted plane in the North Carolina sample dataset region: <br/>
</p>
<pre># set computational region
g.region raster=elev_lid792_1m -p
# get center coordinates as an example
g.region -c
# get terrain height at point
r.what map=elev_lid792_1m coordinates=638650.0,220375.0
# shows elevation: 116.7734
# generate tilted plane
r.plane myplane30 dip=30 az=75 east=638650.0 north=220375.0 \
        elev=116.7734 type=FCELL
</pre><p><i>Figure: Tilted plane shown in NVIZ along with elevation map</i></p> <h2>AUTHORS</h2>
<p>Stefan Jäger (1994), University of Heidelberg during a stay at USGS <br/> Updated to GRASS 5.7 by Michael Barton, Arizona State University <br/> Full rewrite for GRASS 7 by Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.plane source code (history)</p>
<p>Latest change: Tuesday Apr 29 06:15:53 2025 in commit: 14f53105a219d361c75919765a39ecaedaf0650a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
