---
title: "gdal-raster-pansharpen(1)"
name: "gdal-raster-pansharpen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-pansharpen/"
description: "gdal-raster-pansharpen – Perform a pansharpen operation"
---

<p>gdal-raster-pansharpen – Perform a pansharpen operation</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster pansharpen [OPTIONS] &lt;INPUT&gt; &lt;SPECTRAL&gt;... &lt;OUTPUT&gt;
Perform a pansharpen operation.
Positional arguments:
  -i, --panchromatic, --input &lt;INPUT&gt;                      Input panchromatic raster dataset [required] [not available in pipelines]
  --spectral &lt;SPECTRAL&gt;                                    Input spectral band dataset [1.. values] [required]
  -o, --output &lt;OUTPUT&gt;                                    Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                               Display help message and exit
  --json-usage                                             Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                   Configuration option [may be repeated]
  -q, --quiet                                              Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;      Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                    Creation option [may be repeated] [not available in pipelines]
  --overwrite                                              Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                           Mutually exclusive with --append
  --append                                                 Append as a subdataset to existing output [not available in pipelines]
                                                           Mutually exclusive with --overwrite
  -r, --resampling &lt;RESAMPLING&gt;                            Resampling algorithm. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average (default: cubic)
  --weights &lt;WEIGHTS&gt;                                      Weight for each input spectral band [may be repeated]
  --nodata &lt;NODATA&gt;                                        Override nodata value of input bands
  --bit-depth &lt;BIT-DEPTH&gt;                                  Override bit depth of input bands
  --spatial-extent-adjustment &lt;SPATIAL-EXTENT-ADJUSTMENT&gt;  Select behavior when bands have not the same extent. SPATIAL-EXTENT-ADJUSTMENT=union|intersection|none|none-without-warning (default: union)
  -j, --num-threads &lt;NUM-THREADS&gt;                          Number of jobs (or ALL_CPUS) (default: ALL_CPUS)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster pansharpen</b> performs a pan-sharpening operation. It can create a &quot;classic&quot; output dataset (such as GeoTIFF), or a VRT dataset describing the pan-sharpening operation.</p>
<p>It takes as input a one-band panchromatic dataset and several spectral bands, generally at a lower resolution than the panchromatic band. The output is a multi-band dataset (with as many bands as input panchromatic bands), enhanced at the resolution of the panchromatic band.</p>
<p>All bands should be in the same coordinate reference system.</p>
<p>More details can be found in the <i>Pansharpened VRT</i> section.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--bit-depth &lt;val&gt;</b></dt> 
<dd>Specify the bit depth of the panchromatic and spectral bands (e.g. 12). If not specified, the NBITS metadata item from the panchromatic band will be used if it exists.</dd>
</dl><dl> 
<dt><b>-i, --panchromatic, --input &lt;INPUT&gt;</b></dt> 
<dd>Dataset with panchromatic band. [required]</dd>
</dl><dl> 
<dt><b>-j, --num-threads &lt;value&gt;</b></dt> 
<dd>Specify number of threads to use to do the resampling and pan-sharpening itself. Can be an integer number or <b>ALL_CPUS</b> (the default)</dd>
</dl><dl> 
<dt><b>--nodata &lt;val&gt;</b></dt> 
<dd>Specify nodata value for bands. Used for the resampling and pan-sharpening computation itself. If not set, deduced from the input bands, provided they have a consistent setting.</dd>
</dl><dl> 
<dt><b>-r, --resampling nearest|bilinear|cubic|cubicspline|lanczos|average</b></dt> 
<dd>Select a resampling algorithm. <b>cubic</b> is the default.</dd>
</dl><dl> 
<dt><b>--spatial-extent-adjustment union|intersection|none|none-without-warning</b></dt> 
<dd>Select behavior when bands have not the same extent. See <i>SpatialExtentAdjustment</i> documentation in <i>Pansharpened VRT</i> <b>union</b> is the default.</dd>
</dl><dl> 
<dt><b>--spectral &lt;spectral_dataset&gt;[,band=&lt;num&gt;]</b></dt> 
<dd>Dataset with one or several spectral bands. [required] <p>If the band option is not specified, all bands of the dataset are taken into account. Otherwise, only the specified (num)th band. The same dataset can be repeated several times.</p> </dd>
</dl><dl> 
<dt><b>--weights &lt;WEIGHTS&gt;</b></dt> 
<dd>Specify a weight for the computation of the pseudo panchromatic value. There must be as many values as input spectral bands.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: With spectral bands in a single dataset</h3> 
<pre>gdal raster pansharpen panchro.tif rgb.tif pansharpened_out.tif
</pre>
<h3>Example 2: With a few spectral bands from a single dataset, reordered</h3> 
<pre>gdal raster pansharpen panchro.tif bgr.tif,band=3 bgr.tif,band=2 bgr.tif,band=1 pansharpened_out.tif
</pre>
<h3>Example 3: With spectral bands in several datasets</h3> 
<pre>gdal raster pansharpen panchro.tif red.tif green.tif blue.tif pansharpened_out.tif
</pre>
<h3>Example 4: Specifying weights</h3> 
<pre>gdal raster pansharpen -w 0.7,0.2,0.1 panchro.tif multispectral.tif pansharpened_out.tif
</pre>
<h3>Example 5: Select RGB bands from a RGBNir multispectral dataset while computing the pseudo panchromatic intensity on the 4 RGBNir bands</h3> 
<pre>gdal raster pipeline read panchro.tif ! pansharpen rgbnir.tif ! select 1,2,3 ! write pansharpened_out.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
