---
title: "gdal-raster-aspect(1)"
name: "gdal-raster-aspect"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-aspect/"
description: "gdal-raster-aspect – Generate an aspect map"
---

<p>gdal-raster-aspect – Generate an aspect map</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster aspect [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Generate an aspect map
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
  --convention &lt;CONVENTION&gt;                            Convention for output angles. CONVENTION=azimuth|trigonometric-angle (default: azimuth)
  --gradient-alg &lt;GRADIENT-ALG&gt;                        Algorithm used to compute terrain gradient. GRADIENT-ALG=Horn|ZevenbergenThorne (default: Horn)
  --zero-for-flat                                      Whether to output zero for flat areas
  --no-edges                                           Do not try to interpolate values at dataset edges or close to nodata values
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster aspect</b> generates an aspect map, from any GDAL-supported elevation raster.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p>
<p>It outputs a 32-bit float raster with values between 0° and 360° representing the azimuth that slopes are facing. The definition of the azimuth is such that: - 0° means that the slope is facing the North, - 90° it's facing the East, - 180° it's facing the South - and 270° it's facing the West (provided that the top of your input raster is north oriented).</p>
<p>The aspect value -9999 is used as the nodata value to indicate undefined aspect in flat areas with slope=0.</p>
<p>A nodata value in the target dataset will also be emitted if at least one pixel set to the nodata value is found in the 3x3 window centered around each source pixel. By default, the algorithm will compute values at image edges or if a nodata value is found in the 3x3 window, by interpolating missing values, unless <i>--no-edges</i> is specified, in which case a 1-pixel border around the image will be set with the nodata value.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Index (starting at 1) of the band to which the aspect must be computed.</dd>
</dl><dl> 
<dt><b>--convention azimuth|trigonometric-angle</b></dt> 
<dd>Convention for output angles. <p>Defaults to <b>azimuth</b>, that is to say: - 0° means that the slope is facing the North, - 90° it's facing the East, - 180° it's facing the South - and 270° it's facing the West (provided that the top of your input raster is north oriented).</p> <p>If set to <b>trigonometric-angle</b>, - 0° means that the slope is facing the East, - 90° it's facing the North, - 180° it's facing the West - and 270° it's facing the South</p> </dd>
</dl><dl> 
<dt><b>--gradient-alg Horn|ZevenbergenThorne</b></dt> 
<dd>Algorithm used to compute terrain gradient. The default is <b>Horn</b>. The literature suggests Zevenbergen &amp; Thorne to be more suited to smooth landscapes, whereas Horn's formula to perform better on rougher terrain.</dd>
</dl><dl> 
<dt><b>--no-edges</b></dt> 
<dd>Do not try to interpolate values at dataset edges or close to nodata values</dd>
</dl><dl> 
<dt><b>--zero-for-flat</b></dt> 
<dd>Whether to output zero for flat areas. By default, flat areas where the slope is null will be assigned a nodata value (-9999). When setting this option, they are set to 0.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Generates an aspect map from a DTED0 file.</h3> 
<pre>$ gdal raster aspect n43.dt0 out.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
