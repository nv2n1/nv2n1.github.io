---
title: "gdal-raster-stack(1)"
name: "gdal-raster-stack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-stack/"
description: "gdal-raster-stack – Combine together input bands into a multi-band output, either virtual (VRT) or materialized"
---

<p>gdal-raster-stack – Combine together input bands into a multi-band output, either virtual (VRT) or materialized</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster stack [OPTIONS] &lt;INPUTS&gt;... &lt;OUTPUT&gt;
Combine together input bands into a multi-band output, either virtual (VRT) or materialized.
Positional arguments:
  -i, --input &lt;INPUTS&gt;                                            Input raster datasets (or specify a @&lt;filename&gt; to point to a file containing filenames) [1.. values] [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                           Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                                      Display help message and exit
  --json-usage                                                    Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                          Configuration option [may be repeated]
  -q, --quiet                                                     Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;             Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                           Creation option [may be repeated] [not available in pipelines]
  --overwrite                                                     Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                                  Mutually exclusive with --append
  --append                                                        Append as a subdataset to existing output [not available in pipelines]
                                                                  Mutually exclusive with --overwrite
  -b, --band &lt;BAND&gt;                                               Input band(s) (1-based index) [may be repeated]
  --absolute-path                                                 Whether the path to the input datasets should be stored as an absolute path
  --resolution &lt;xres&gt;,&lt;yres&gt;|same|average|common|highest|lowest&gt;  Target resolution (in destination CRS units) (default: same)
  --bbox &lt;BBOX&gt;                                                   Target bounding box as xmin,ymin,xmax,ymax (in destination CRS units)
  --target-aligned-pixels                                         Round target extent to target resolution
  --input-nodata &lt;INPUT-NODATA&gt;                                   Set nodata values for input bands. [1.. values]
  --output-nodata &lt;OUTPUT-NODATA&gt;                                 Set nodata values at the destination band level. [1.. values]
  --hide-nodata                                                   Makes the destination band not report the NoData.
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                             Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                               Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p>This program combine together input bands from GDAL datasets into a dataset, that can be either a virtual stack in the <i>VRT (Virtual Dataset)</i> format, or in a more conventional raster format such as GeoTIFF.</p>
<p>All bands of each input file are added as separate output bands, unless <i>-b</i> is specified to select a subset of them.</p>
<p>The list of input GDAL datasets can be specified at the end of the command line or put in a text file (one filename per line) for very long lists. Wildcards '*', '?' or '['] of <i>VSIGlob()</i> can be used, even on files located on network file systems such as /vsis3/, /vsigs/, /vsiaz/, etc.</p>
<p>Stating with GDAL 3.12, this command can also be used as the first step of <i>gdal raster pipeline</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--absolute-path</b></dt> 
<dd>Added in version 3.12.0.  <p>When writing a VRT file, enables writing the absolute path of the input datasets. By default, input filenames are written in a relative way with respect to the VRT filename (when possible).</p> </dd>
</dl><dl> 
<dt><b>-b, --band &lt;band&gt;</b></dt> 
<dd>Select an input &lt;band&gt; to be processed. Bands are numbered from 1. If input bands not set all bands will be added to the output. Multiple <i>-b</i> switches may be used to select a set of input bands.</dd>
</dl><dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents of output file. The values must be expressed in georeferenced units. If not specified, the extent of the output is the minimum bounding box of the set of source rasters. Pixels within the extent of the output but not covered by a source raster will be read as valid pixels with a value of zero unless a NODATA value is specified using <i>--output-nodata</i>.</dd>
</dl><dl> 
<dt><b>--hide-nodata</b></dt> 
<dd>Even if any band contains nodata value, giving this option makes the output band not report the NoData. Useful when you want to control the background color of the dataset.</dd>
</dl><dl> 
<dt><b>--input-nodata &lt;value&gt;[,&lt;value&gt;]...</b></dt> 
<dd>Set nodata values for input bands (different values can be supplied for each band). If the option is not specified, the intrinsic nodata settings on the source datasets will be used (if they exist). The value set by this option is written in the NODATA element of each <b>ComplexSource</b> element.</dd>
</dl><dl> 
<dt><b>--output-nodata &lt;value&gt;[,&lt;value&gt;]...</b></dt> 
<dd>Set nodata values at the output band level (different values can be supplied for each band). If more than one value is supplied, all values should be quoted to keep them together as a single operating system argument. If the option is not specified, intrinsic nodata settings on the first dataset will be used (if they exist). The value set by this option is written in the <b>NoDataValue</b> element of each <b>VRTRasterBand element</b>. Use a value of <i>None</i> to ignore intrinsic nodata settings on the source datasets.</dd>
</dl><dl> 
<dt><b>--resolution {&lt;xres,yres&gt;|same|highest|lowest|average}</b></dt> 
<dd>In case the resolution of all input files is not the same, the <i>--resolution</i> flag enables the user to control the way the output resolution is computed. <p><i>same</i>, the default, checks that all source rasters have the same resolution and errors out when this is not the case.</p> <p><i>highest</i> will pick the smallest values of pixel dimensions within the set of source rasters.</p> <p><i>lowest</i> will pick the largest values of pixel dimensions within the set of source rasters.</p> <p><i>average</i> will compute an average of pixel dimensions within the set of source rasters.</p> <p><i>common</i> determines the greatest common divisor of the source pixel dimensions, e.g. 0.2 for source pixel dimensions of 0.4 and 0.6.</p> <p>&lt;xres&gt;,&lt;yres&gt;. The values must be expressed in georeferenced units. Both must be positive values.</p> </dd>
</dl><dl> 
<dt><b>--target-aligned-pixels</b></dt> 
<dd>(target aligned pixels) align the coordinates of the extent of the output file to the values of the <i>--resolution</i>, such that the aligned extent includes the minimum extent. Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Make a RGB stack from 3 single-band input files</h3> 
<pre>gdal raster stack red.tif green.tif blue.tif rgb.tif
</pre>
<h3>Example 2: Make a virtual (VRT) stack from 2 single-band input files</h3> 
<pre>gdal raster stack raster1.tif raster2.tif result.vrt
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
