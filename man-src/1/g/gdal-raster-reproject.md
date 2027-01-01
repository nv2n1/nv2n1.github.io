---
title: "gdal-raster-reproject(1)"
name: "gdal-raster-reproject"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-reproject/"
description: "gdal-raster-reproject – Reproject a raster dataset"
---

<p>gdal-raster-reproject – Reproject a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster reproject [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Reproject a raster dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                       Mutually exclusive with --append
  --append                                             Append as a subdataset to existing output [not available in pipelines]
                                                       Mutually exclusive with --overwrite
  -s, --input-crs &lt;INPUT-CRS&gt;                          Input CRS
  --like &lt;DATASET&gt;                                     Dataset to use as a template for target bounds, CRS, size and nodata
  -d, --output-crs &lt;OUTPUT-CRS&gt;                        Output CRS
  -r, --resampling &lt;RESAMPLING&gt;                        Resampling method. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum (default: nearest)
  --resolution &lt;xres&gt;,&lt;yres&gt;                           Target resolution (in destination CRS units)
                                                       Mutually exclusive with --size
  --size &lt;width&gt;,&lt;height&gt;                              Target size in pixels
                                                       Mutually exclusive with --resolution
  --bbox &lt;BBOX&gt;                                        Target bounding box (in destination CRS units)
  --bbox-crs &lt;BBOX-CRS&gt;                                CRS of target bounding box
  -j, --num-threads &lt;NUM-THREADS&gt;                      Number of jobs (or ALL_CPUS) (default: ALL_CPUS)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --target-aligned-pixels                              Round target extent to target resolution
  --input-nodata &lt;INPUT-NODATA&gt;                        Set nodata values for input bands ('None' to unset). [1.. values]
  --output-nodata &lt;OUTPUT-NODATA&gt;                      Set nodata values for output bands ('None' to unset). [1.. values]
  --add-alpha                                          Adds an alpha mask band to the destination when the source raster have none.
  --wo, --warp-option &lt;NAME&gt;=&lt;VALUE&gt;                   Warping option(s) [may be repeated]
  --to, --transform-option &lt;NAME&gt;=&lt;VALUE&gt;              Transform option(s) [may be repeated]
  --et, --error-threshold &lt;ERROR-THRESHOLD&gt;            Error threshold</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster reproject</b> can be used to reproject a raster dataset. The program can reproject to any supported projection.</p>
<p>First, <b>gdal raster reproject</b> must determine the extent and resolution of the output, if these have not been specified using <i>--bbox</i> and <i>--resolution</i>. These are determined by transforming a sample of points from the source CRS to the destination CRS. Details of the procedure can be found in the documentation for <i>GDALSuggestedWarpOutput()</i>. If multiple inputs are provided to <b>gdal raster reproject</b>, the output extent will be calculated to cover all of them, at a resolution consistent with the highest-resolution input.</p>
<p>Once the dimensions of the output image have been determined, <b>gdal raster reproject</b> divides the output image into chunks that can be processed independently. <b>gdal raster reproject</b> then iterates over scanlines in these chunks, and for each output pixel determines a rectangular region of source pixels that contribute to the value of the output pixel. The dimensions of this rectangular region are typically determined by estimating the relative scales of the source and destination raster, but can be manually specified (see documentation of the <b>XSCALE</b> parameter in <i>GDALWarpOptions::papszWarpOptions</i>). Because the source region is a simple rectangle, it is not possible for an output pixel to be associated with source pixels from both sides of the antimeridian or pole (when transforming from geographic coordinates).</p>
<p>The rectangular region of source pixels is then provided to a function that performs the resampling algorithm selected with <i>--resampling</i>. Depending on the resampling algorithm and relative scales of the source and destination rasters, source pixels may be weighted either according to the approximate fraction of the source pixel that is covered by the destination pixel (e.g., &quot;mean&quot; and &quot;sum&quot; resampling), or by horizontal and vertical Cartesian distances between the center of the source pixel and the center of the target pixel (e.g., bilinear or cubic spline resampling). In the latter case, the relative weight of an individual source pixel is determined by the product of the weights determined for its row and column; the diagonal Cartesian distance is not calculated.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--add-alpha</b></dt> 
<dd>Create an output alpha band to identify nodata (unset/transparent) pixels. Value 0 is used for fully transparent pixels. The maximum value for the alpha band, for fully opaque pixels, depends on the data type and the presence of the NBITS band metadata item. If it is present, the maximum value is 2^NBITS-1. Otherwise, if NBITS is not set and the alpha band is of type UInt16 (resp. Int16), 65535 (resp. 32767) is used. Otherwise, 255 is used. The maximum value can also be overridden with <b>--wo DST_ALPHA_MAX=&lt;value&gt;</b>.</dd>
</dl><dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents of output file to be created (in target SRS by default, or in the SRS specified with <i>--bbox-crs</i>)</dd>
</dl><dl> 
<dt><b>--bbox-crs &lt;BBOX-CRS&gt;</b></dt> 
<dd>Specifies the SRS in which to interpret the coordinates given with <i>--bbox</i>. <p>The coordinate reference systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p>If the SRS has an explicit vertical datum that points to a geoid grid, and the input dataset is a single band dataset, a vertical correction will be applied to the values of the dataset.</p> <p>This must not be confused with <i>--output-crs</i> which is the target SRS of the output dataset. <i>--bbox-crs</i> is a convenience e.g. when knowing the output coordinates in a geodetic long/lat SRS, but still wanting a result in a projected coordinate system.</p> </dd>
</dl><dl> 
<dt><b>--like &lt;DATASET&gt;</b></dt> 
<dd>Name of GDAL input dataset that serves as a template for default values of options <i>--size</i>, <i>--resolution</i> <i>--output-crs</i> and <i>--bbox</i> Note that the pixel values will <i>not</i> be copied, and that spatial registration of the template dataset through mechanisms such as GCP, RPC or geolocation array is ignored.</dd>
</dl><dl> 
<dt><b>--et, --error-threshold &lt;ERROR-THRESHOLD&gt;</b></dt> 
<dd>Error threshold for transformation approximation, expressed as a number of source pixels. Defaults to 0.125 pixels unless the <b>RPC_DEM</b> transformer option is specified, in which case an exact transformer, i.e. <b>--error-threshold=0</b>, will be used.</dd>
</dl><dl> 
<dt><b>-j, --num-threads &lt;value&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Number of jobs to run at once. Default: number of CPUs detected.</p> </dd>
</dl><dl> 
<dt><b>--input-crs, -s &lt;INPUT-CRS&gt;</b></dt> 
<dd>Set input spatial reference. If not specified the SRS found in the input dataset will be used. <p>The coordinate reference systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p>If the SRS has an explicit vertical datum that points to a geoid grid, and the input dataset is a single band dataset, a vertical correction will be applied to the values of the dataset.</p> </dd>
</dl><dl> 
<dt><b>--input-nodata &lt;NODATA&gt;</b></dt> 
<dd>Set nodata masking values for input bands (different values can be supplied for each band). If more than one value is supplied all values should be quoted to keep them together as a single operating system argument. Masked values will not be used in interpolation (details given in <i>Nodata / source validity mask handling</i>) <p>Use a value of <b>None</b> to ignore intrinsic nodata settings on the source dataset.</p> <p>When this option is set to a non-<b>None</b> value, it causes the <b>UNIFIED_SRC_NODATA</b> warping option (see <i>GDALWarpOptions::papszWarpOptions</i>) to be set to <b>YES</b>, if it is not explicitly set.</p> <p>If <b>--input-nodata</b> is not explicitly set, but the source dataset has nodata values, they will be taken into account, with <b>UNIFIED_SRC_NODATA</b> at <b>PARTIAL</b> by default.</p> </dd>
</dl><dl> 
<dt><b>--output-crs, -d, &lt;OUTPUT-CRS&gt;</b></dt> 
<dd>Set output spatial reference. If not specified the SRS found in the input dataset will be used. <p>The coordinate reference systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p>If the SRS has an explicit vertical datum that points to a geoid grid, and the input dataset is a single band dataset, a vertical correction will be applied to the values of the dataset.</p> </dd>
</dl><dl> 
<dt><b>--output-nodata &lt;NODATA&gt;</b></dt> 
<dd>Set nodata values for output bands (different values can be supplied for each band). If more than one value is supplied all values should be quoted to keep them together as a single operating system argument. New files will be initialized to this value and if possible the nodata value will be recorded in the output file. Use a value of <b>None</b> to ensure that nodata is not defined. If this argument is not used then nodata values will be copied from the source dataset. Note that a number of output formats, including GeoTIFF, do not support different per-band nodata values, but a single one for all bands.</dd>
</dl><dl> 
<dt><b>-r, --resampling &lt;RESAMPLING&gt;</b></dt> 
<dd>Resampling method to use. Available methods are: <p><b>nearest</b>: nearest neighbour resampling (default, fastest algorithm, worst interpolation quality).</p> <p><b>bilinear</b>: bilinear resampling.</p> <p><b>cubic</b>: cubic resampling.</p> <p><b>cubicspline</b>: cubic spline resampling.</p> <p><b>lanczos</b>: Lanczos windowed sinc resampling.</p> <p><b>average</b>: average resampling, computes the weighted average of all non-NODATA contributing pixels.</p> <p><b>rms</b> root mean square / quadratic mean of all non-NODATA contributing pixels</p> <p><b>mode</b>: mode resampling, selects the value which appears most often of all the sampled points. In the case of ties, the first value identified as the mode will be selected.</p> <p><b>max</b>: maximum resampling, selects the maximum value from all non-NODATA contributing pixels.</p> <p><b>min</b>: minimum resampling, selects the minimum value from all non-NODATA contributing pixels.</p> <p><b>med</b>: median resampling, selects the median value of all non-NODATA contributing pixels.</p> <p><b>q1</b>: first quartile resampling, selects the first quartile value of all non-NODATA contributing pixels.</p> <p><b>q3</b>: third quartile resampling, selects the third quartile value of all non-NODATA contributing pixels.</p> <p><b>sum</b>: compute the weighted sum of all non-NODATA contributing pixels</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>When downsampling is performed (use of <i>--resolution</i> or <i>--size</i>), existing overviews (either internal/implicit or external ones) on the source image will be used by default by selecting the closest overview to the desired output resolution. The resampling method used to create those overviews is generally not the one you specify through the <i>-r</i> option.</p><dl> 
<dt><b>--resolution &lt;xres&gt;,&lt;yres&gt;</b></dt> 
<dd>Set output file resolution (in target georeferenced units). <p>If not specified (or not deduced from <i>--size</i>), the program will, in the general case, generate an output raster with xres=yres.</p> <p>If neither <i>--resolution</i> nor <i>--size</i> are specified, that no reprojection is involved (including taking into account geolocation arrays or RPC), the resolution of the source file(s) will be preserved (in previous version, an output raster with xres=yres was always generated).</p> <p>Mutually exclusive with <i>--size</i>.</p> </dd>
</dl><dl> 
<dt><b>--size &lt;width&gt;,&lt;height&gt;</b></dt> 
<dd>Set output file size in pixels and lines. If width or height is set to 0, the other dimension will be guessed from the computed resolution. <p>Mutually exclusive with <i>--resolution</i>.</p> </dd>
</dl><dl> 
<dt><b>--target-aligned-pixels</b></dt> 
<dd>Align the coordinates of the extent of the output file to the values of the <i>--resolution</i>, such that the aligned extent includes the minimum extent (edges lines/columns that are detected as blank, before actual warping, will be removed). Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values.</dd>
</dl><dl> 
<dt><b>--to, --transform-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Set a transformer option suitable to pass to <i>GDALCreateGenImgProjTransformer2()</i>. See <i>GDALCreateRPCTransformerV2()</i> for RPC specific options. <p>To match the gdalwarp -rpc option, use --to METHOD=RPC</p> </dd>
</dl><dl> 
<dt><b>--wo, --warp-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Set a warp option. The <i>GDALWarpOptions::papszWarpOptions</i> docs show all options. Multiple options may be listed.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Append input raster as a new subdataset to an existing output file. Only works with drivers that support adding subdatasets such as <i>GTiff -- GeoTIFF File Format</i> and <i>GPKG -- GeoPackage raster</i> This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress bar and some warning messages.</dd>
</dl><h2>NODATA / SOURCE VALIDITY MASK HANDLING</h2>
<p>Invalid values in source pixels, either identified through a nodata value metadata set on the source band, a mask band, an alpha band (for an alpha band, a value of 0 means invalid. Other values are used for blending values) or the use of <i>--input-nodata</i> will not be used in interpolation. The details of how it is taken into account depends on the resampling kernel:</p> <ul> <li>for nearest resampling, for each target pixel, the coordinate of its center is projected back to source coordinates and the source pixel containing that coordinate is identified. If this source pixel is invalid, the target pixel is considered as nodata.</li> <li>for bilinear, cubic, cubicspline and lanczos, for each target pixel, the coordinate of its center is projected back to source coordinates and a corresponding source pixel is identified. If this source pixel is invalid, the target pixel is considered as nodata (in this case, valid pixels within the kernel radius would not be considered). Given that those resampling kernels have a non-null kernel radius, this source pixel is just one among other several source pixels, and it might be possible that there are invalid values in those other contributing source pixels. The weights used to take into account those invalid values will be set to zero to ignore them.</li> <li>for the other resampling methods, source pixels contributing to the target pixel are ignored if invalid. Only the valid ones are taken into account. If there are none, the target pixel is considered as nodata.</li>
</ul><h2>APPROXIMATE TRANSFORMATION</h2>
<p>By default <b>gdal raster reproject</b> uses a linear approximator for the transformations with a permitted error of 0.125 pixels in the source dataset. For each processing chunk, the approximator precisely transforms three points per output scanline (the start, middle, and end) from a row and column in the output dataset to a row and column in the source dataset. It then compares a linear approximation of the center point coordinates to the precisely transformed value. If the sum of the horizontal and vertical errors is less than the error threshold then the remaining source points are approximated using linear interpolation between the start and middle point, and between the middle and end point. If the error exceeds the threshold, the scanline is split into two sections and the approximator is recursively applied to each section until the error is less than the threshold or all points have been exactly computed.</p>
<p>Note that a processing chunk does not necessarily correspond to a whole destination scanline. If the output dataset is tiled, its shape will typically be one or several tiles. The <b>OPTIMIZE_SIZE</b> warping option can also influence the shape of the processing chunk. Consequently, for a single (non-zero) value of the error threshold, the linear approximation might result in slightly different values in coordinate transformation, but all of them within the permitted error.</p>
<p>The error threshold (in source dataset pixels) can be controlled with the <i>--error-threshold</i> switch. If you want to compare a true pixel-by-pixel reprojection use <b>--error-threshold=0</b> which disables this approximator entirely.</p> <h2>FREQUENTLY ASKED QUESTIONS</h2>
<p>Q1. Why does the quality of the output looks so bad (no anti-aliasing)?</p>
<p>Did you specify a resampling method, with <i>--resampling</i>, other than the default nearest neighbour?</p>
<p>Q2. Why do I get slightly different results whether the output dataset is tiled or not?</p>
<p>This is related to the fact that an approximate coordinate transformation is used by default to speed-up computation. If you want to get the same results whether the output is tiled or not, set <i>--error-threshold</i> to zero. Note, however, that this will only work for relatively small images; other factors can still result in different result. See following question (Q3).</p>
<p>Q3. Why do I observe artifacts, that look like resolution changes and are aligned with rectangular areas of the output raster, when warping sufficiently large rasters, particularly in areas where the reprojection involves significant deformation and only with non-nearest resampling ?</p>
<p>The warping engine operates on rectangular areas of the output dataset (generally aligned with tile boundaries for a compressed tile dataset).</p>
<p>During reprojection, a single source pixel does not generally correspond to a single output pixel. The resampling method must therefore properly account for this and compute a ratio between the number of source and target pixels in the horizontal (X) and vertical (Y) directions. These ratios are computed per warping chunk. This maximizes the local quality of the warping but has the downside of creating visual discontinuities between warping chunks.</p>
<p>If you favor a seamless result, you may manually specify the XSCALE and YSCALE warping options with <i>--wo</i>. The XSCALE (resp. YSCALE) value is the ratio expressing the resampling factor, i.e. the number of destination pixels per source pixel, along the horizontal (resp. vertical) axis. It equals to one for no resampling, is below one for downsampling, and above one for upsampling.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Reproject a GeoTIFF file to CRS EPSG:32632 (&quot;WGS 84 / UTM zone 32N&quot;)</h3> 
<pre>$ gdal raster reproject --output-crs=EPSG:32632 in.tif out.tif --overwrite
</pre>
<h3>Example 2: Converting a raster that uses an embedded CRS without a known identifier</h3>
<p>In this example, the input file has an embedded CRS defined in WKT2 but without an associated identifier, and it will be reprojected to the known <i>ESRI:54052</i> CRS identifier.</p>
<p>Using <b>&quot;PROFILE=BASELINE&quot;</b> creates a <i>PAM</i> file that stores the CRS using the <b>ESRI:54052</b> identifier, instead of embedding CRS information in GeoTIFF metadata tags. See <i>GTiff</i> <b>PROFILE</b>.</p> 
<pre>$ gdal raster reproject --creation-option &quot;PROFILE=BASELINE&quot; --output-crs=ESRI:54052 input.tif output.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
