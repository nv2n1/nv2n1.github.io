---
title: "r.null(1)"
name: "r-null"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-null/"
description: "r.null – Manages NULL-values of given raster map."
---

<p><i></i><b>r.null</b> - Manages NULL-values of given raster map.</p> <h2>KEYWORDS</h2>
<p>raster, map management, null data, no-data</p> <h2>SYNOPSIS</h2>
<p>r.null r.null --help r.null [-fincrz] map=name [setnull=val[-val][,val[-val],...]] [null=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Only do the work if the map is floating-point</dd> 
<dt><b>-i</b></dt> 
<dd>Only do the work if the map is integer</dd> 
<dt><b>-n</b></dt> 
<dd>Only do the work if the map doesn’t have a NULL-value bitmap file</dd> 
<dt><b>-c</b></dt> 
<dd>Create NULL-value bitmap file validating all data cells</dd> 
<dt><b>-r</b></dt> 
<dd>Remove NULL-value bitmap file</dd> 
<dt><b>-z</b></dt> 
<dd>Re-create NULL-value bitmap file (to compress or uncompress)</dd> 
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
<dd>Name of raster map for which to edit null values</dd> 
<dt><b>setnull</b>=<i>val[-val][,</i><i>val[-val]</i>,...]</dt> 
<dd>List of cell values to be set to NULL</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>The value to replace the null value by</dd>
</dl><h2>DESCRIPTION</h2>
<p>The function of <i>r.null</i> is to explicitly create the NULL-value bitmap file. The intended usage is to update maps that do not have a NULL-value bitmap file (i.e. to indicate for each pixel if zero is a valid value or is to be considered as NULL, i.e. no data value). The module does not work with reclassified or external maps.</p>
<p>The design is flexible. Ranges of values can be set to NULL and/or the NULL value can be eliminated and replace with a specified value.</p>
<p>The <b>setnull</b> parameter is used to specify values in the ranges to be set to NULL. A range is either a single value (e.g., 5.3), or a pair of values (e.g., 4.76-34.56). Existing NULL-values are left NULL, unless the null argument is requested.</p>
<p>The <b>null</b> parameter eliminates the NULL value and replaces it with value. This argument is applied only to existing NULL values, and not to the NULLs created by the setnull argument.</p> <h2>NOTES</h2>
<p>Note that the value is restricted to integer if the map is an integer map.</p> <h3>r.null and reclassified maps</h3>
<p><i>r.null</i> does not support reclassified maps because, if <i>r.null</i> was run on the reclass raster it would alter the original and any other reclass rasters of the original. Therefore <i>r.null</i> does not allow recoding reclassified maps (products of <i>r.reclass</i>). <br/> As a workaround, the way to recode such a map is: The user creates a raster map out of the reclassified map by copying it: <br/>
</p>
<pre>r.mapcalc &quot;newmap = reclass&quot;
</pre> <h3>NULL data compression</h3>
<p>By default no data files (i.e., NULL files) are not compressed unless a specific environment variable is set. The NULL file compression must be explicitly turned on with export GRASS_COMPRESS_NULLS=1. <br/> Warning: such raster maps can then only be opened with GRASS GIS 7.2.0 or later. NULL file compression can be managed with <b>r.null -z</b>.</p> <h3>External maps</h3>
<p>From the r.external documentation: GDAL-linked (<i>r.external</i>) maps do not have or use a NULL bitmap, hence <i>r.null</i> cannot manipulate them directly. Here NULL cells are those whose value matches the value reported by the GDALGetRasterNoDataValue() function. To introduce additional NULL values to a computation based on a GDAL-linked raster, the user needs to either create a mask with with <i>r.mask</i> and then &quot;apply&quot; it using e.g. <i>r.resample</i> or <i>r.mapcalc</i>, or use <i>r.mapcalc</i> to create a copy with the appropriate categories changed to NULL (if() condition).</p> <h2>EXAMPLES</h2>
<p>Set specific values of a classified map to NULL: <br/>
</p>
<pre>r.null map=landcover.30m setnull=21,22
</pre>
<p>Set NULL-values of a map to a specific value: <br/>
</p>
<pre>r.null map=fields null=99
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.compress,</i> <i>r.support,</i> <i>r.quant</i> <i></i></p> <h2>AUTHOR</h2>
<p>U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.null source code (history)</p>
<p>Latest change: Friday Mar 07 10:39:45 2025 in commit: 4b9d1a2dcde590db4ab3ba1cbbb50af2768aed25</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
