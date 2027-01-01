---
title: "gdal-raster-overview-add(1)"
name: "gdal-raster-overview-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-overview-add/"
description: "gdal-raster-overview-add – Add overviews to a raster dataset"
---

<p>gdal-raster-overview-add – Add overviews to a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster overview add [OPTIONS] &lt;INPUT&gt;
Adding overviews.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;         Dataset (to be updated in-place, unless --external) [required]
Common Options:
  -h, --help                             Display help message and exit
  --json-usage                           Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                 Configuration option [may be repeated]
  -q, --quiet                            Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --overview-src &lt;OVERVIEW-SRC&gt;          Source overview dataset [may be repeated]
                                         Mutually exclusive with --levels
  --external                             Add external overviews
  -r, --resampling &lt;RESAMPLING&gt;          Resampling method. RESAMPLING=nearest|average|cubic|cubicspline|lanczos|bilinear|gauss|average_magphase|rms|mode
  --levels &lt;LEVELS&gt;                      Levels / decimation factors [may be repeated]
                                         Mutually exclusive with --overview-src
  --min-size &lt;MIN-SIZE&gt;                  Maximum width or height of the smallest overview level.
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;  Overview creation option [may be repeated]
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;      Open options [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster overview add</b> can be used to build or rebuild overview images for most supported file formats with one of several downsampling algorithms.</p>
<p>Starting with GDAL 3.12, <b>gdal raster overview add</b> can be used as a step of a pipeline. In that case virtual overviews are generated at the output of the step, and can potentially be materialized in the final write step, when writing a GeoTIFF file with the COPY_SRC_OVERVIEWS creation option, or when writing to a COG (Cloud Optimized GeoTIFF) file.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Overview creation options. May be repeated.</p> <p>Many formats have one or more optional creation options that can be used to control particulars about the created overviews. Options available can be obtained by looking at the <b>OverviewCreationOptionList</b> returned by <b>gdal --format &lt;FORMAT-NAME&gt;</b>.</p> <p>Most formats will support external overviews in a GeoTIFF file in a side-car file of extension <b>.ovr</b>. You can consult the <i>overview creation options for GeoTIFF</i>.</p> </dd>
</dl><dl> 
<dt><b>--dataset &lt;DATASET&gt;</b></dt> 
<dd>Dataset name, to be updated in-place by default (unless <i>--external</i> is specified). Required for standalone execution, implicit when run as a pipeline step</dd>
</dl><dl> 
<dt><b>--external</b></dt> 
<dd>Create external <b>.ovr</b> overviews as GeoTIFF files. Not available when run as a pipeline step.</dd>
</dl><dl> 
<dt><b>--levels &lt;level1,level2,...&gt;</b></dt> 
<dd>A list of overview levels to build. Each overview level must be an integer value greater or equal to 2. <p>When explicit levels are not specified,</p> </dd>
</dl> <ul> <li>If there are already existing overviews, the corresponding levels will be used to refresh them if no explicit levels are specified.</li> <li>Otherwise, appropriate overview power-of-two factors will be selected until the smallest overview is smaller than the value of the <i>--min-size</i> switch.</li>
</ul>
<p>Mutually exclusive with <i>--overview-src</i></p><dl> 
<dt><b>--min-size &lt;val&gt;</b></dt> 
<dd>Maximum width or height of the smallest overview level. Only taken into account if explicit levels are not specified. Defaults to 256.</dd>
</dl><dl> 
<dt><b>--overview-src &lt;INPUT&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Add specified input raster datasets as overviews of the target dataset. Source overviews may come from any GDAL supported format, provided they have the same number of bands and geospatial extent than the target dataset.</p> <p>That mode is currently only implemented when the target dataset is in GeoTIFF format, or when using <i>--external</i>.</p> <p>Mutually exclusive with <i>--levels</i></p> </dd>
</dl><dl> 
<dt><b>-r, --resampling {nearest|average|cubic|cubicspline|lanczos|bilinear|gauss|average_magphase|rms|mode}</b></dt> 
<dd>Select a resampling algorithm. The default is <b>nearest</b>, which is generally not appropriate if sub-pixel accuracy is desired. <p>When refreshing existing TIFF overviews, the previously used method, as noted in the RESAMPLING metadata item of the overview, will be used if <i>-r</i> is not specified.</p> <p>The available methods are:</p> <p><b>nearest</b> applies a nearest neighbour (simple sampling) resampler.</p> <p><b>average</b> computes the average of all non-NODATA contributing pixels. This is a weighted average taking into account properly the weight of source pixels not contributing fully to the target pixel.</p> <p><b>bilinear</b> applies a bilinear convolution kernel.</p> <p><b>cubic</b> applies a cubic convolution kernel.</p> <p><b>cubicspline</b> applies a B-Spline convolution kernel.</p> <p><b>lanczos</b> applies a Lanczos windowed sinc convolution kernel.</p> <p><b>gauss</b> applies a Gaussian kernel before computing the overview, which can lead to better results than simple averaging in e.g case of sharp edges with high contrast or noisy patterns. The advised level values should be 2, 4, 8, ... so that a 3x3 resampling Gaussian kernel is selected.</p> <p><b>average_magphase</b> averages complex data in mag/phase space.</p> <p><b>rms</b> computes the root mean squared / quadratic mean of all non-NODATA contributing pixels</p> <p><b>mode</b> selects the value which appears most often of all the sampled points.</p> </dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create overviews, embedded in the supplied TIFF file, with automatic computation of levels</h3> 
<pre>gdal raster overview add -r average abc.tif
</pre>
<h3>Example 2: Create overviews, embedded in the supplied TIFF file</h3> 
<pre>gdal raster overview add -r average --levels=2,4,8,16 abc.tif
</pre>
<h3>Example 3: Create an external compressed GeoTIFF overview file from the ERDAS .IMG file</h3> 
<pre>gdal raster overview add --external --levels=2,4,8,16 --co COMPRESS=YES erdas.img
</pre>
<h3>Example 4: Create an external JPEG-compressed GeoTIFF overview file from a 3-band RGB dataset</h3>
<p>If the dataset is a writable GeoTIFF, you also need to add the <i>--external</i> option to force the generation of external overview.</p> 
<pre>gdal raster overview add --co OVERVIEW=JPEG --co PHOTOMETRIC=YCBCR \
                         --co INTERLEAVE=PIXEL rgb_dataset.ext 2 4 8 16
</pre>
<h3>Example 5: Create overviews for a specific subdataset</h3>
<p>For example, one of potentially many raster layers in a GeoPackage (the &quot;filename&quot; parameter must be driver prefix, filename and subdataset name, like e.g. shown by gdalinfo):</p> 
<pre>gdal raster overview add GPKG:file.gpkg:layer
</pre>
<h3>Example 6: Add 3 existing datasets at scale 1:25K, 1:50K and 1:100K as overviews of my.tif.</h3> 
<pre>gdal raster overview add --overview-src ovr_25k.tif --overview-src ovr_50k.tif --overview-src ovr_100k.tif --dataset my.tif
</pre>
<h3>Example 7: Create a COG file with non power-of-two overview levels.</h3> 
<pre>gdal pipeline read input.tif ! reproject --output-crs=EPSG:4326 ! add overview --levels 16,64,128 ! write output.tif --format=COG
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
