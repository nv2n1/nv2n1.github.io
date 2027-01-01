---
title: "gdal-raster-update(1)"
name: "gdal-raster-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-update/"
description: "gdal-raster-update – Update the destination raster with the content of the input one."
---

<p>gdal-raster-update – Update the destination raster with the content of the input one.</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster update [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Update the destination raster with the content of the input one.
Positional arguments:
  -i, --input &lt;INPUT&gt;                        Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                      Output raster dataset [required]
Common Options:
  -h, --help                                 Display help message and exit
  --json-usage                               Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                     Configuration option [may be repeated]
  -q, --quiet                                Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --geometry &lt;GEOMETRY&gt;                      Clipping geometry (WKT or GeoJSON)
  --geometry-crs &lt;GEOMETRY-CRS&gt;              CRS of clipping geometry
  -r, --resampling &lt;RESAMPLING&gt;              Resampling method. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum (default: nearest)
  --no-update-overviews                      Do not update existing overviews
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;        Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;          Open options [may be repeated] [not available in pipelines]
  --wo, --warp-option &lt;NAME&gt;=&lt;VALUE&gt;         Warping option(s) [may be repeated]
  --to, --transform-option &lt;NAME&gt;=&lt;VALUE&gt;    Transform option(s) [may be repeated]
  --et, --error-threshold &lt;ERROR-THRESHOLD&gt;  Error threshold</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster update</b> can be used to update an existing output raster dataset with the pixel values of the input raster, doing reprojection if the input and output datasets do not have the same coordinate reference systems. The extent, size, resolution or coordinate reference system of the output dataset are not modified by this operation.</p>
<p>Overviews are updated by this command (using <i>gdal raster overview refresh</i>), unless <i>--no-update-overviews</i> is specified.</p>
<p>Starting with GDAL 3.13, <b>gdal raster update</b> can be used as a step of a pipeline, with the input dataset being the output of the previous step.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--et, --error-threshold &lt;ERROR-THRESHOLD&gt;</b></dt> 
<dd>Error threshold for transformation approximation, expressed as a number of input pixels. Defaults to 0.125 pixels unless the <b>RPC_DEM</b> transformer option is specified, in which case an exact transformer, i.e. <b>--error-threshold=0</b>, will be used.</dd>
</dl><dl> 
<dt><b>--geometry &lt;WKT_or_GeoJSON&gt;</b></dt> 
<dd>Geometry as a WKT or GeoJSON string of a polygon (or multipolygon) to which to restrict the update. If the input geometry is GeoJSON, its CRS is assumed to be WGS84, unless there is a CRS defined in the GeoJSON geometry or <i>--geometry-crs</i> is specified. If the input geometry is WKT, its CRS is assumed to be the one of the input dataset, unless <i>--geometry-crs</i> is specified. The X and Y axis are the &quot;GIS friendly ones&quot;, that is X is longitude or easting, and Y is latitude or northing.</dd>
</dl><dl> 
<dt><b>--geometry-crs &lt;CRS&gt;</b></dt> 
<dd>CRS in which the coordinate values of <i>--geometry</i> are expressed. If not specified, it is assumed to be the CRS of the input dataset. The geometry will be reprojected from the geometry-crs to the CRS of the dataset being updated.</dd>
</dl><dl> 
<dt><b>--no-update-overviews</b></dt> 
<dd>Do not update existing overviews.</dd>
</dl><dl> 
<dt><b>--to, --transform-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Set a transformer option suitable to pass to <i>GDALCreateGenImgProjTransformer2()</i>. See <i>GDALCreateRPCTransformerV2()</i> for RPC specific options.</dd>
</dl><dl> 
<dt><b>-r, --resampling &lt;RESAMPLING&gt;</b></dt> 
<dd>Resampling method to use. Available methods are: <p><b>nearest</b>: nearest neighbour resampling (default, fastest algorithm, worst interpolation quality).</p> <p><b>bilinear</b>: bilinear resampling.</p> <p><b>cubic</b>: cubic resampling.</p> <p><b>cubicspline</b>: cubic spline resampling.</p> <p><b>lanczos</b>: Lanczos windowed sinc resampling.</p> <p><b>average</b>: average resampling, computes the weighted average of all non-NODATA contributing pixels.</p> <p><b>rms</b> root mean square / quadratic mean of all non-NODATA contributing pixels</p> <p><b>mode</b>: mode resampling, selects the value which appears most often of all the sampled points. In the case of ties, the first value identified as the mode will be selected.</p> <p><b>max</b>: maximum resampling, selects the maximum value from all non-NODATA contributing pixels.</p> <p><b>min</b>: minimum resampling, selects the minimum value from all non-NODATA contributing pixels.</p> <p><b>med</b>: median resampling, selects the median value of all non-NODATA contributing pixels.</p> <p><b>q1</b>: first quartile resampling, selects the first quartile value of all non-NODATA contributing pixels.</p> <p><b>q3</b>: third quartile resampling, selects the third quartile value of all non-NODATA contributing pixels.</p> <p><b>sum</b>: compute the weighted sum of all non-NODATA contributing pixels</p> </dd>
</dl><dl> 
<dt><b>--wo, --warp-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Set a warp option. The <i>GDALWarpOptions::papszWarpOptions</i> docs show all options. Multiple options may be listed.</dd>
</dl><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Update existing out.tif with content of in.tif using cubic interpolation</h3> 
<pre>$ gdal raster update -r cubic in.tif out.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
