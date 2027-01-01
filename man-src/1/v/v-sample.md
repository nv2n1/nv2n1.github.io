---
title: "v.sample(1)"
name: "v-sample"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-sample/"
description: "v.sample – Samples a raster map at vector point locations."
---

<p><i></i><b>v.sample</b> - Samples a raster map at vector point locations.</p> <h2>KEYWORDS</h2>
<p>vector, sampling, raster</p> <h2>SYNOPSIS</h2>
<p>v.sample v.sample --help v.sample input=name [layer=string] column=name output=name raster=name [method=string] [zscale=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector point map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to use for comparison</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map to store differences</dd> 
<dt><b>raster</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be sampled</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Sampling interpolation method <br/> Options: <i>nearest, bilinear, bicubic</i> <br/> Default: <i>nearest</i> <br/> <b>nearest</b>: Nearest-neighbor interpolation <br/> <b>bilinear</b>: Bilinear interpolation <br/> <b>bicubic</b>: Bicubic interpolation</dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Scaling factor for values read from raster map <br/> Sampled values will be multiplied by this factor <br/> Default: <i>1.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.sample</i> samples a GRASS raster map at the point locations in the input file by either cubic convolution interpolation, bilinear interpolation, or nearest neighbor sampling (default).</p>
<p>This program may be especially useful when sampling for cross validation of interpolations whose output is a raster map.</p> <h2>NOTES</h2>
<p>The output points will have the easting and northing of the input points. The input category value is used. The input attribute, raster value and difference is written to output.</p>
<p>When NULL values are encountered for a cell, zero value is used instead. In these cases, more acurrate results may be obtained by using the default nearest neighbor comparisons.</p>
<p>This program may not work properly with lat-long data when the <b>-bc</b> flags are used.</p>
<p>When interpolation is done (i.e., the <b>-bc</b> flags are used), values are assumed to be located at the centroid of grid cells. Therefore, current resolution settings are important.</p> <h2>EXAMPLE</h2>
<p>Comparison of &quot;elev_ned_30m&quot; and &quot;elev_srtm_30m&quot; North Carolina sample dataset elevation models at random positions: <br/>
</p>
<pre># set computational region:
 g.region raster=elev_srtm_30m -p
# generate random points:
 v.random output=random n=100
# add table with one column:
 v.db.addtable random col=&quot;elev_srtm30 double precision&quot;
# transfer elevations at random points into table:
 v.what.rast map=random rast=elev_srtm_30m col=elev_srtm30
# verify:
 v.db.select random
# perform sampling on other elevation map:
 v.sample in=random col=elev_srtm30 rast=elev_ned_30m out=elev_samples
#verify:
 v.db.select elev_samples
#univariate statistics of differences between elevation maps:
 v.univar elev_samples column=diff type=point
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>v.random,</i> <i>v.what.rast</i> <i></i> <i>Image Sampling Methods</i> - GRASS Tutorial on <i>s.sample</i> (available as s.sample-tutorial.ps.gz)</p> <h2>AUTHORS</h2>
<p>James Darrell McCauley <br/> when he was at: Agricultural Engineering Purdue University</p>
<p>Updated for GRASS 5.0 by Eric G. Miller <br/> Updated for GRASS 5.7 by Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: v.sample source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
