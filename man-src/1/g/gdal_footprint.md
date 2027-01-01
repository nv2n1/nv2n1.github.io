---
title: "gdal_footprint(1)"
name: "gdal_footprint"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_footprint/"
description: "gdal_footprint – Compute footprint of a raster."
---

<p>gdal_footprint – Compute footprint of a raster.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal_footprint [--help] [--long-usage] [--help-general]
                      [-b &lt;band&gt;]... [-combine_bands VAR]
                      [[-ovr &lt;index&gt;]|[-srcnodata "&lt;value&gt;[ &lt;value&gt;]..."]]
                      [-t_cs VAR] [-t_srs &lt;srs_def&gt;] [-split_polys]
                      [-convex_hull] [-densify &lt;value&gt;] [-simplify &lt;value&gt;]
                      [-min_ring_area &lt;value&gt;] [-max_points &lt;value&gt;|unlimited]
                      [--quiet] [-oo &lt;NAME&gt;=&lt;VALUE&gt;]... [-of &lt;output_format&gt;]
                      [[-location_field_name &lt;field_name&gt;]|[-no_location]]
                      [-write_absolute_path] [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
                      [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... [-lyr_name &lt;value&gt;] [-overwrite]
                      &lt;src_filename&gt; &lt;dst_filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdal_footprint</b> utility can be used to compute the footprint of a raster file, taking into account nodata values (or more generally the mask band attached to the raster bands), and generating polygons/multipolygons corresponding to areas where pixels are valid, and write to an output vector file.</p>
<p>The <b>nearblack</b> utility may be run as a pre-processing step to generate proper mask bands.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster footprint</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Band(s) of interest. Between 1 and the number of bands of the raster. May be specified multiple times. If not specified, all bands are taken into account. The way multiple bands are combined is controlled by <i>-combine_bands</i></dd>
</dl><dl> 
<dt><b>-combine_bands union|intersection</b></dt> 
<dd>Defines how the mask bands of the selected bands are combined to generate a single mask band, before being vectorized. The default value is <b>union</b>: that is a pixel is valid if it is valid at least for one of the selected bands. <b>intersection</b> means that a pixel is valid only if it is valid for all selected bands.</dd>
</dl><dl> 
<dt><b>-ovr &lt;index&gt;</b></dt> 
<dd>To specify which overview level of source file must be used, when overviews are available on the source raster. By default the full resolution level is used. The index is 0-based, that is 0 means the first overview level. This option is mutually exclusive with <i>-srcnodata</i>.</dd>
</dl><dl> 
<dt><b>-srcnodata &quot;&lt;value&gt;[ &lt;value&gt;]...&quot;</b></dt> 
<dd>Set nodata values for input bands (different values can be supplied for each band). If a single value is specified, it applies to all selected bands. If more than one value is supplied, there should be as many values as the number of selected bands, and all values should be quoted to keep them together as a single operating system argument. If the option is not specified, the intrinsic mask band of each selected bands will be used.</dd>
</dl><dl> 
<dt><b>-t_cs pixel|georef</b></dt> 
<dd>Target coordinate system. By default if the input dataset is georeferenced, <b>georef</b> is implied, that is the footprint geometry will be expressed as coordinates in the CRS of the raster (or the one specified with <i>-t_srs</i>). If specifying <b>pixel</b>, the coordinates of the footprint geometry are column and line indices.</dd>
</dl><dl> 
<dt><b>-t_srs &lt;srs_def&gt;</b></dt> 
<dd>Target CRS of the output file. The &lt;srs_def&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. Specifying this option implies -t_cs georef The footprint is reprojected from the CRS of the source raster to the specified CRS.</dd>
</dl><dl> 
<dt><b>-split_polys</b></dt> 
<dd>When specified, multipolygons are split as several features each with one single polygon.</dd>
</dl><dl> 
<dt><b>-convex_hull</b></dt> 
<dd>When specified, the convex hull of (multi)polygons is computed.</dd>
</dl><dl> 
<dt><b>-densify &lt;value&gt;</b></dt> 
<dd>The specified value of this option is the maximum distance between 2 consecutive points of the output geometry. The unit of the distance is in pixels if <i>-t_cs</i> equals <b>pixel</b>, or otherwise in georeferenced units of the source raster. This option is applied before the reprojection implied by <i>-t_srs</i>.</dd>
</dl><dl> 
<dt><b>-simplify &lt;value&gt;</b></dt> 
<dd>The specified value of this option is the tolerance used to merge consecutive points of the output geometry using the <i>OGRGeometry::Simplify()</i> method. The unit of the distance is in pixels if <i>-t_cs</i> equals <b>pixel</b>, or otherwise in georeferenced units of the target vector dataset. This option is applied after the reprojection implied by <i>-t_srs</i>.</dd>
</dl><dl> 
<dt><b>-min_ring_area &lt;value&gt;</b></dt> 
<dd>Minimum value for the area of a ring The unit of the area is in square pixels if <i>-t_cs</i> equals <b>pixel</b>, or otherwise in georeferenced units of the target vector dataset. This option is applied after the reprojection implied by <i>-t_srs</i></dd>
</dl><dl> 
<dt><b>-max_points &lt;value&gt;|unlimited</b></dt> 
<dd>Maximum number of points of each output geometry (not counting the closing point of each ring, which is always identical to the first point). The default value is 100. <b>unlimited</b> can be used to remove that limitation.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific)</dd>
</dl><dl> 
<dt><b>-of &lt;ogr_format&gt;</b></dt> 
<dd>Select the output format. Use the short format name. Guessed from the file extension if not specified</dd>
</dl><dl> 
<dt><b>-location_field_name &lt;field_name&gt;</b></dt> 
<dd>Added in version 3.9.0.  <p>Specifies the name of the field in the resulting vector dataset where the path of the input dataset will be stored. The default field name is &quot;location&quot;. To prevent writing the path of the input dataset, use <i>-no_location</i></p> </dd>
</dl><dl> 
<dt><b>-no_location</b></dt> 
<dd>Added in version 3.9.0.  <p>Turns off the writing of the path of the input dataset as a field in the output vector dataset.</p> </dd>
</dl><dl> 
<dt><b>-write_absolute_path</b></dt> 
<dd>Added in version 3.9.0.  <p>Enables writing the absolute path of the input dataset. By default, the filename is written in the location field exactly as specified on the command line.</p> </dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific)</dd>
</dl><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific)</dd>
</dl><dl> 
<dt><b>-lyr_name &lt;value&gt;</b></dt> 
<dd>Name of the target layer. <b>footprint</b> if not specified.</dd>
</dl><dl> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite the target layer if it exists.</dd>
</dl><dl> 
<dt><b>&lt;src_filename&gt;</b></dt> 
<dd>The source raster file name.</dd>
</dl><dl> 
<dt><b>&lt;dst_filename&gt;</b></dt> 
<dd>The destination vector file name. If the file and the output layer exist, the new footprint is appended to them, unless <i>-overwrite</i> is used.</dd>
</dl><p>Post-vectorization geometric operations are applied in the following order:</p> <ul> <li>optional splitting (<i>-split_polys</i>)</li> <li>optional densification (<i>-densify</i>)</li> <li>optional reprojection (<i>-t_srs</i>)</li> <li>optional filtering by minimum ring area (<i>-min_ring_area</i>)</li> <li>optional application of convex hull (<i>-convex_hull</i>)</li> <li>optional simplification (<i>-simplify</i>)</li> <li>limitation of number of points (<i>-max_points</i>)</li>
</ul><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALFootprint()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Compute the footprint of a GeoTIFF file as a GeoJSON file</h3> 
<pre>gdal_footprint -t_srs EPSG:4326 input.tif output.geojson
</pre>
<p>The footprint will be written using WGS84 longitude, latitude coordinates, regardless of the spatial reference system used by the input raster.</p> <h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
