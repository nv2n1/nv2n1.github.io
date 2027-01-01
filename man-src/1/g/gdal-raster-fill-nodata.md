---
title: "gdal-raster-fill-nodata(1)"
name: "gdal-raster-fill-nodata"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-fill-nodata/"
description: "gdal-raster-fill-nodata – Fill nodata values in a raster dataset"
---

<p>gdal-raster-fill-nodata – Fill nodata values in a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster fill-nodata [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Fill nodata raster regions by interpolation from edges.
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
  -b, --band &lt;BAND&gt;                                    Input band (1-based index) (default: 1)
  -d, --max-distance &lt;MAX_DISTANCE&gt;                    The maximum distance (in pixels) that the algorithm will search out for values to interpolate. (default: 100)
  -s, --smoothing-iterations &lt;SMOOTHING_ITERATIONS&gt;    The number of 3x3 average filter smoothing iterations to run after the interpolation to dampen artifacts. The default is zero smoothing iterations. (default: 0)
  --mask &lt;MASK&gt;                                        Use the first band of the specified file as a validity mask (zero is invalid, non-zero is valid).
  --strategy &lt;STRATEGY&gt;                                By default, pixels are interpolated using an inverse distance weighting (invdist). It is also possible to choose a nearest neighbour (nearest) strategy.. STRATEGY=invdist|nearest (default: invdist)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster fill-nodata</b> fills nodata areas by interpolating from valid pixels around the edges of the area.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i> (since GDAL 3.12)</p>
<p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Select an input &lt;BAND&gt; to be processed. Bands are numbered from 1. Default is the first band of the input dataset.</dd>
</dl><dl> 
<dt><b>--mask &lt;MASK&gt;</b></dt> 
<dd>Use the first band of the specified file as a validity mask (zero is invalid, non-zero is valid).</dd>
</dl><dl> 
<dt><b>--max-distance &lt;MAX_DISTANCE&gt;</b></dt> 
<dd>Specifies the maximum distance (in pixels) that the algorithm will search out for values to interpolate. Default is 100 pixels.</dd>
</dl><dl> 
<dt><b>--smoothing-iterations &lt;SMOOTHING_ITERATIONS&gt;</b></dt> 
<dd>Specifies the number of smoothing iterations to apply to the filled raster. This can help to reduce artifacts in the filled areas. Default is 0 iterations.</dd>
</dl><dl> 
<dt><b>--strategy &lt;STRATEGY&gt;</b></dt> 
<dd>Select the interpolation &lt;STRATEGY&gt; to use. By default, pixels are interpolated using an inverse distance weighting (<i>invdist</i>). It is also possible to choose a nearest neighbour (<i>nearest</i>) strategy.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Fill nodata areas in a raster</h3>
<p>The command specifies to use the second band of the input raster, 50 px max distance, 3 smoothing iterations and the <i>nearest</i> strategy for interpolation. The output will be saved in <i>output.tif</i>.</p> 
<pre>gdal raster fill-nodata -b 2 --max-distance 50 --smoothing-iterations 3 \
    --strategy nearest --mask mask.tif \
    input.tif output.tif
</pre>
<h2>AUTHOR</h2>
<p>Alessandro Pasotti &lt;elpaso@itopen.it&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
