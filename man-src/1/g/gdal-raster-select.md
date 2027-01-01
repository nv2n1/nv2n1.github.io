---
title: "gdal-raster-select(1)"
name: "gdal-raster-select"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-select/"
description: "gdal-raster-select – Select a subset of bands from a raster dataset"
---

<p>gdal-raster-select – Select a subset of bands from a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster select [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt; &lt;BAND&gt;
Select a subset of bands from a raster dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required] [not available in pipelines]
  -b, --band &lt;BAND&gt;                                    Band(s) (1-based index, 'mask', 'mask:&lt;band&gt;' or color interpretation such as 'red') [1.. values] [required]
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
  --exclude                                            Exclude specified bands
  --mask &lt;MASK&gt;                                        Mask band (1-based index, 'mask', 'mask:&lt;band&gt;' or 'none')
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster select</b> can be used to select and re-order a subset of raster bands from a raster dataset.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--exclude</b></dt> 
<dd>Added in version 3.13.  <p>Modifies the behavior of the algorithm such that all bands are selected, except the ones mentioned by <i>--band</i>.</p> </dd>
</dl><dl> 
<dt><b>--band &lt;BAND&gt;</b></dt> 
<dd>Select one or several input bands. Bands are numbered from 1. Multiple values may be selected to select a set of input bands to write to the output file, or to reorder bands. The special value <b>mask</b> means the mask band of the first band of the input dataset. The mask band of any band can be specified with <b>mask:&lt;band&gt;</b>. A mask band selected with <b>--band</b> will become an ordinary band in the output dataset. <p>Starting with GDAL 3.13, &lt;BAND&gt; can also be a color interpretation such as &quot;red&quot;, &quot;green&quot;, &quot;blue&quot;, &quot;alpha&quot;, &quot;nir&quot;, etc.</p> </dd>
</dl><dl> 
<dt><b>--mask &lt;BAND&gt;</b></dt> 
<dd>Select one input band to create output dataset mask band.. Bands are numbered from 1. The special value <b>mask</b> means the mask band of the first band of the input dataset. The mask band of any band can be specified with <b>mask:&lt;band&gt;</b>. &lt;BAND&gt; can be set to <b>none</b> to avoid copying the global mask of the input dataset if it exists. Otherwise it is copied by default, unless the mask is an alpha channel, or if it is explicitly selected to be a regular band of the output dataset (<b>--band mask</b>)</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Reorder a 3-band dataset with bands ordered Blue, Green, Red to Red, Green, Blue</h3> 
<pre>$ gdal raster select --band 3,2,1 bgr.tif rgb.tif --overwrite
</pre>
<h3>Example 2: Select input bands by their color interpretation</h3> 
<pre>$ gdal raster select --band red,green,blue input.tif rgb.tif --overwrite
</pre>
<h3>Example 3: Convert a RGBA dataset to a YCbCR JPEG compressed GeoTIFF</h3> 
<pre>$ gdal raster select --band 1,2,3 --mask 4 --co COMPRESS=JPEG,PHOTOMETRIC=YCBCR rgba.tif rgb_mask.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
