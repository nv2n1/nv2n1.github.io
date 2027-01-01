---
title: "gdal-raster-resize(1)"
name: "gdal-raster-resize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-resize/"
description: "gdal-raster-resize – Resize a raster dataset"
---

<p>gdal-raster-resize – Resize a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster resize [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Resize a raster dataset without changing the georeferenced extents.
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
  --resolution &lt;xres&gt;,&lt;yres&gt;                           Target resolution (in destination CRS units)
                                                       Mutually exclusive with --size
  --size &lt;width[%]&gt;,&lt;height[%]&gt;                        Target size in pixels (or percentage if using '%' suffix) [required]
                                                       Mutually exclusive with --resolution
  -r, --resampling &lt;RESAMPLING&gt;                        Resampling method. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|mode (default: nearest)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster resize</b> can be used to resize a raster dataset without changing the georeferenced extents.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-r, --resampling &lt;RESAMPLING&gt;</b></dt> 
<dd>Resampling method to use. Available methods are: <p><b>nearest</b>: nearest neighbour resampling (default, fastest algorithm, worst interpolation quality).</p> <p><b>bilinear</b>: bilinear resampling.</p> <p><b>cubic</b>: cubic resampling.</p> <p><b>cubicspline</b>: cubic spline resampling.</p> <p><b>lanczos</b>: Lanczos windowed sinc resampling.</p> <p><b>average</b>: average resampling, computes the weighted average of all non-NODATA contributing pixels.</p> </dd>
</dl><dl> 
<dt><b>--resolution &lt;xres&gt;,&lt;yres&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Set output file resolution (in target georeferenced units).</p> <p>Mutually exclusive with <i>--size</i>.</p> </dd>
</dl><dl> 
<dt><b>--size &lt;width[%]&gt;,&lt;height[%]&gt;</b></dt> 
<dd>Set output raster width and height, expressed in pixels, or percentage if using the <b>%</b> suffix. If the width or the height is set to 0, the other dimension will be guessed from the computed resolution. <p>Mutually exclusive with <i>--resolution</i>.</p> </dd>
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
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Resize a dataset to 1000 columns and 500 lines using cubic resampling</h3> 
<pre>$ gdal raster resize --size=1000,500 -r cubic in.tif out.tif --overwrite
</pre>
<h3>Example 2: Resize a dataset to half size using cubic resampling</h3> 
<pre>$ gdal raster resize --size=50%,50% -r cubic in.tif out.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
