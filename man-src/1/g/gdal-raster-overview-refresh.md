---
title: "gdal-raster-overview-refresh(1)"
name: "gdal-raster-overview-refresh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-overview-refresh/"
description: "gdal-raster-overview-refresh – Refresh overviews"
---

<p>gdal-raster-overview-refresh – Refresh overviews</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster overview refresh [OPTIONS] &lt;INPUT&gt;
Refresh overviews.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;     Dataset (to be updated in-place, unless --external) [required]
Common Options:
  -h, --help                         Display help message and exit
  --json-usage                       Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;             Configuration option [may be repeated]
  -q, --quiet                        Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --external                         Refresh external overviews
  -r, --resampling &lt;RESAMPLING&gt;      Resampling method. RESAMPLING=nearest|average|cubic|cubicspline|lanczos|bilinear|gauss|average_magphase|rms|mode
  --levels &lt;LEVELS&gt;                  Levels / decimation factors [may be repeated]
  --bbox &lt;BBOX&gt;                      Bounding box to refresh
                                     Mutually exclusive with --like, --use-source-timestamp
  --like &lt;LIKE&gt;                      Use extent of dataset(s) [may be repeated]
                                     Mutually exclusive with --bbox, --use-source-timestamp
  --use-source-timestamp             Use timestamp of VRT or GTI sources as refresh criterion
                                     Mutually exclusive with --bbox, --like
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;  Open options [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster overview refresh</b> can be used to refresh existing overviews of a dataset. By default all overviews are refreshed, but it is also possible to restrict the refreshed overviews by level and/or extent.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,ymax&gt;</b></dt> 
<dd>This option performs a partial refresh of existing overviews, in the region of interest specified by georeferenced coordinates, in CRS units. <p>'x' is longitude values for geographic CRS and easting for projected CRS. 'y' is latitude values for geographic CRS and northing for projected CRS.</p> </dd>
</dl><dl> 
<dt><b>--dataset &lt;DATASET&gt;</b></dt> 
<dd>Dataset name, to be updated in-place by default (unless <i>--external</i> is specified). Required.</dd>
</dl><dl> 
<dt><b>--external</b></dt> 
<dd>Refresh external <b>.ovr</b> overviews.</dd>
</dl><dl> 
<dt><b>--levels &lt;level1,level2,...&gt;</b></dt> 
<dd>A list of overview levels to build. Each overview level must be an integer value greater or equal to 2. <p>If not specified all existing overviews are refreshed.</p> </dd>
</dl><dl> 
<dt><b>--like &lt;filename1&gt;[,&lt;filenameN&gt;]...</b></dt> 
<dd>This option performs a partial refresh of existing overviews, in the region of interest specified by one or several filenames (names separated by comma). Note that the filenames are only used to determine the regions of interest to refresh. The reference source pixels are the one of the main dataset. By default all existing overview levels will be refreshed, unless explicit levels are specified. See <i>Example 2</i>.</dd>
</dl><dl> 
<dt><b>-r, --resampling {nearest|average|cubic|cubicspline|lanczos|bilinear|gauss|average_magphase|rms|mode}</b></dt> 
<dd>Select a resampling algorithm. The default is <b>nearest</b>, which is generally not appropriate if sub-pixel accuracy is desired. <p>When refreshing existing TIFF overviews, the previously used method, as noted in the RESAMPLING metadata item of the overview, will be used if <i>-r</i> is not specified.</p> <p>The available methods are:</p> <p><b>nearest</b> applies a nearest neighbour (simple sampling) resampler.</p> <p><b>average</b> computes the average of all non-NODATA contributing pixels. This is a weighted average taking into account properly the weight of source pixels not contributing fully to the target pixel.</p> <p><b>bilinear</b> applies a bilinear convolution kernel.</p> <p><b>cubic</b> applies a cubic convolution kernel.</p> <p><b>cubicspline</b> applies a B-Spline convolution kernel.</p> <p><b>lanczos</b> applies a Lanczos windowed sinc convolution kernel.</p> <p><b>gauss</b> applies a Gaussian kernel before computing the overview, which can lead to better results than simple averaging in e.g case of sharp edges with high contrast or noisy patterns. The advised level values should be 2, 4, 8, ... so that a 3x3 resampling Gaussian kernel is selected.</p> <p><b>average_magphase</b> averages complex data in mag/phase space.</p> <p><b>rms</b> computes the root mean squared / quadratic mean of all non-NODATA contributing pixels</p> <p><b>mode</b> selects the value which appears most often of all the sampled points.</p> </dd>
</dl><dl> 
<dt><b>--use-source-timestamp</b></dt> 
<dd>This option performs a partial refresh of existing overviews of a <i>VRT -- GDAL Virtual Format</i> or <i>GTI -- GDAL Raster Tile Index</i> file with an external overview. It checks the modification timestamp of all the sources of the VRT and regenerate the overview for areas corresponding to sources whose timestamp is more recent than the external overview of the VRT. By default all existing overview levels will be refreshed, unless explicit levels are specified. See <i>Example 1</i>.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Refresh external overviews of a VRT file using timestamp of source files</h3>
<p>This is needed when for sources have been modified after the .vrt.ovr generation:</p> 
<pre>gdal raster mosaic tile1.tif tile2.tif my.vrt               # create VRT
gdal raster overview add --external -r cubic my.vrt         # initial overview generation
touch tile1.tif                                             # simulate update of one of the source tiles
gdal raster overview refresh --external -r cubic \
                          --use-source-timestamp my.vrt     # refresh overviews
</pre>
<h3>Example 2: Refresh (internal) overviews of a TIFF file</h3> 
<pre>gdal raster mosaic tile1.tif tile2.tif mosaic.tif       # create mosaic
gdal raster overview add -r cubic mosaic.tif            # initial overview generation
gdalwarp tile1_modif.tif mosaic.tif                     # update mosaic
gdal raster overview refresh --like=tile1.tif my.tif    # refresh overviews
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
