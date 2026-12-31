---

title: "gdaladdo(1)"
name: "gdaladdo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdaladdo/"
description: "gdaladdo – Builds or rebuilds overview images."
---

<p>gdaladdo – Builds or rebuilds overview images.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdaladdo [--help] [--long-usage] [--help-general]
                [-r nearest|average|rms|gauss|bilinear|cubic|cubicspline|lanczos|average_magphase|mode]
                [-ro] [--quiet] [-b &lt;band&gt;]... [-oo &lt;NAME=VALUE&gt;]...
                [-minsize &lt;val&gt;]
                [[-clean]|[--partial-refresh-from-source-timestamp]|
                [--partial-refresh-from-projwin &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;]|
                [--partial-refresh-from-source-extent &lt;filename1&gt;[,&lt;filenameN&gt;]...]]
                filename [&lt;level&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdaladdo</b> utility can be used to build or rebuild overview images for most supported file formats with one of several downsampling algorithms.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster overview add</i>, <i>gdal raster overview delete</i> and <i>gdal raster overview refresh</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-r {nearest|average|rms|gauss|bilinear|cubic|cubicspline|lanczos|average_magphase|mode}</b></dt> 
<dd>Select a resampling algorithm. The default is <b>nearest</b>, which is generally not appropriate if sub-pixel accuracy is desired. <p>Starting with GDAL 3.9, when refreshing existing TIFF overviews, the previously used method, as noted in the RESAMPLING metadata item of the overview, will be used if <i>-r</i> is not specified.</p> <p>The available methods are:</p> <p><b>nearest</b> applies a nearest neighbour (simple sampling) resampler.</p> <p><b>average</b> computes the average of all non-NODATA contributing pixels. Starting with GDAL 3.1, this is a weighted average taking into account properly the weight of source pixels not contributing fully to the target pixel.</p> <p><b>rms</b> computes the root mean squared / quadratic mean of all non-NODATA contributing pixels (GDAL &gt;= 3.3)</p> <p><b>gauss</b> applies a Gaussian kernel before computing the overview, which can lead to better results than simple averaging in e.g case of sharp edges with high contrast or noisy patterns. The advised level values should be 2, 4, 8, ... so that a 3x3 resampling Gaussian kernel is selected.</p> <p><b>bilinear</b> applies a bilinear convolution kernel.</p> <p><b>cubic</b> applies a cubic convolution kernel.</p> <p><b>cubicspline</b> applies a B-Spline convolution kernel.</p> <p><b>lanczos</b> applies a Lanczos windowed sinc convolution kernel.</p> <p><b>average_magphase</b> averages complex data in mag/phase space.</p> <p><b>mode</b> selects the value which appears most often of all the sampled points.</p> </dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Select an input band <b>band</b> for overview generation. Band numbering starts from 1. Multiple <i>-b</i> switches may be used to select a set of input bands to generate overviews.</dd>
</dl><dl> 
<dt><b>-ro</b></dt> 
<dd>open the dataset in read-only mode, in order to generate external overview (for GeoTIFF especially).</dd>
</dl><dl> 
<dt><b>-clean</b></dt> 
<dd>remove all overviews.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific)</dd>
</dl><dl> 
<dt><b>-minsize &lt;val&gt;</b></dt> 
<dd>Maximum width or height of the smallest overview level. Only taken into account if explicit levels are not specified. Defaults to 256.</dd>
</dl><dl> 
<dt><b>--partial-refresh-from-source-timestamp</b></dt> 
<dd>Added in version 3.8.  <p>This option performs a partial refresh of existing overviews, when &lt;filename&gt; is a VRT file with an external overview. It checks the modification timestamp of all the sources of the VRT and regenerate the overview for areas corresponding to sources whose timestamp is more recent than the external overview of the VRT. By default all existing overview levels will be refreshed, unless explicit levels are specified. See <i>Example 7</i>.</p> </dd>
</dl><dl> 
<dt><b>--partial-refresh-from-projwin &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>Added in version 3.8.  <p>This option performs a partial refresh of existing overviews, in the region of interest specified by georeference coordinates where &lt;ulx&gt; is the X value of the upper left corner, &lt;uly&gt; is the Y value of the upper left corner, &lt;lrx&gt; is the X value of the lower right corner and &lt;lry&gt; is the Y value of the lower right corner. By default all existing overview levels will be refreshed, unless explicit levels are specified.</p> </dd>
</dl><dl> 
<dt><b>--partial-refresh-from-source-extent &lt;filename1&gt;[,&lt;filenameN&gt;]...</b></dt> 
<dd>Added in version 3.8.  <p>This option performs a partial refresh of existing overviews, in the region of interest specified by one or several filenames (names separated by comma). Note that the filenames are only used to determine the regions of interest to refresh. The reference source pixels are the one of the main dataset. By default all existing overview levels will be refreshed, unless explicit levels are specified. See <i>Example 8</i>.</p> </dd>
</dl><dl> 
<dt><b>&lt;filename&gt;</b></dt> 
<dd>The file to build overviews for (or whose overviews must be removed).</dd>
</dl><dl> 
<dt><b>&lt;levels&gt;</b></dt> 
<dd>A list of integral overview levels to build. Ignored with <i>-clean</i> option.</dd>
</dl> <p>Levels are no longer required to build overviews. In which case, appropriate overview power-of-two factors will be selected until the smallest overview is smaller than the value of the -minsize switch.</p><p>Starting with GDAL 3.9, if there are already existing overviews, the corresponding levels will be used to refresh them if no explicit levels are specified.</p>
<p>gdaladdo will honour properly NODATA_VALUES tuples (special dataset metadata) so that only a given RGB triplet (in case of a RGB image) will be considered as the nodata value and not each value of the triplet independently per band.</p>
<p>Selecting a level value like <b>2</b> causes an overview level that is 1/2 the resolution (in each dimension) of the base layer to be computed. If the file has existing overview levels at a level selected, those levels will be recomputed and rewritten in place.</p>
<p>For internal GeoTIFF overviews (or external overviews in GeoTIFF format), note that -clean does not shrink the file. A later run of gdaladdo with overview levels will cause the file to be expanded, rather than reusing the space of the previously deleted overviews. If you just want to change the resampling method on a file that already has overviews computed, you don't need to clean the existing overviews.</p>
<p>Some format drivers do not support overviews at all. Many format drivers store overviews in a secondary file with the extension .ovr that is actually in TIFF format. By default, the GeoTIFF driver stores overviews internally to the file operated on (if it is writable), unless the -ro flag is specified.</p>
<p>Most drivers also support an alternate overview format using Erdas Imagine format. To trigger this use the <i>USE_RRD=YES</i> configuration option (<i>Example 5</i>). This will place the overviews in an associated .aux file suitable for direct use with Imagine or ArcGIS as well as GDAL applications. (e.g. --config USE_RRD YES)</p> <h2>EXTERNAL OVERVIEWS IN GEOTIFF FORMAT</h2>
<p>External overviews created in TIFF format may be compressed using the <i>COMPRESS_OVERVIEW</i> configuration option. All compression methods, supported by the GeoTIFF driver, are available here. (e.g. <b>--config COMPRESS_OVERVIEW DEFLATE</b>). The photometric interpretation can be set with the <i>PHOTOMETRIC_OVERVIEW</i> =RGB/YCBCR/... configuration option, and the interleaving with the <i>INTERLEAVE_OVERVIEW</i> =PIXEL/BAND configuration option.</p>
<p>Since GDAL 3.6, <i>COMPRESS_OVERVIEW</i> and <i>INTERLEAVE_OVERVIEW</i> are honoured when creating internal overviews of TIFF files.</p>
<p>For JPEG compressed external and internal overviews, the JPEG quality can be set with <b>--config JPEG_QUALITY_OVERVIEW value</b>.</p>
<p>For WEBP compressed external and internal overviews, the WEBP quality level can be set with <b>--config WEBP_LEVEL_OVERVIEW value</b>. If not set, will default to 75.</p>
<p>For WEBP compressed external and internal overviews, the WEBP lossless/lossy switch can be set with <b>--config WEBP_LOSSLESS_OVERVIEW value</b>. If not set, will default to NO (lossy). Added in GDAL 3.6.0</p>
<p>For LERC compressed external and internal overviews, the max error threshold can be set with <b>--config MAX_Z_ERROR_OVERVIEW value</b>. If not set, will default to 0 (lossless). Added in GDAL 3.4.1</p>
<p>For DEFLATE or LERC_DEFLATE compressed external and internal overviews, the compression level can be set with <b>--config ZLEVEL_OVERVIEW value</b>. If not set, will default to 6. Added in GDAL 3.4.1</p>
<p>For ZSTD or LERC_ZSTD compressed external and internal overviews, the compression level can be set with <b>--config ZSTD_LEVEL_OVERVIEW value</b>. If not set, will default to 9. Added in GDAL 3.4.1</p>
<p>For JPEG-XL compressed external and internal overviews, the following settings can be set since GDAL 3.9.0:</p> <ul> <li>Whether compression should be lossless with <b>--config JXL_LOSSLESS_OVERVIEW YES|NO</b>. Default is YES</li> <li>Level of effort with <b>--config JXL_EFFORT_OVERVIEW value</b>, with value between 1(fast) and 9(flow). Default is 5</li> <li>Distance level for lossy compression with <b>--config JXL_DISTANCE_OVERVIEW value</b>, with value: 0=mathematically lossless, 1.0=visually lossless, usual range [0.5,3]. Default is 1.0. Ignored if JXL_LOSSLESS_OVERVIEW is YES</li> <li>Distance level for lossy compression of alpha channel with <b>--config JXL_ALPHA_DISTANCE_OVERVIEW value</b>, with value: 0=mathematically lossless, 1.0=visually lossless, usual range [0.5,3]. Default is the same value as JXL_DISTANCE_OVERVIEW. Ignored if JXL_LOSSLESS_OVERVIEW is YES</li>
</ul><p>For LZW, ZSTD or DEFLATE compressed external overviews, the predictor value can be set with <b>--config PREDICTOR_OVERVIEW 1|2|3</b>.</p>
<p>To produce the smallest possible JPEG-In-TIFF overviews, you should use:</p> 
<pre>--config COMPRESS_OVERVIEW JPEG --config PHOTOMETRIC_OVERVIEW YCBCR --config INTERLEAVE_OVERVIEW PIXEL
</pre>
<p>External overviews can be created in the BigTIFF format by using the <i>BIGTIFF_OVERVIEW</i> configuration option: <b>--config BIGTIFF_OVERVIEW {IF_NEEDED|IF_SAFER|YES|NO}</b>.</p>
<p>The default value is IF_SAFER. The behavior of this option is exactly the same as the BIGTIFF creation option documented in the GeoTIFF driver documentation.</p> <ul> <li>YES forces BigTIFF.</li> <li>NO forces classic TIFF.</li> <li>IF_NEEDED will only create a BigTIFF if it is clearly needed (uncompressed, and overviews larger than 4GB).</li> <li>IF_SAFER will create BigTIFF if the resulting file <i>might</i> exceed 4GB.</li>
</ul><p>Sparse GeoTIFF overview files (that is tiles which are omitted if all their pixels are at the nodata value, when there's one, or at 0 otherwise) can be obtained with <b>--config SPARSE_OK_OVERVIEW ON</b>. Added in GDAL 3.4.1</p>
<p>See the documentation of the <i>GTiff -- GeoTIFF File Format</i> driver for further explanations on all those options.</p> <h2>SETTING BLOCKSIZE IN GEOTIFF OVERVIEWS</h2>
<p><b>--config GDAL_TIFF_OVR_BLOCKSIZE &lt;size&gt;</b></p>
<p>Example: <b>--config GDAL_TIFF_OVR_BLOCKSIZE 256</b></p>
<p>Default value is 128, or starting with GDAL 3.1, if creating overviews on a tiled GeoTIFF file, the tile size of the full resolution image. Note: without this setting, the file can have the full resolution image with a blocksize different from overviews blocksize.(e.g. full resolution image at blocksize 256, overviews at blocksize 128)</p> <h2>NODATA / SOURCE VALIDITY MASK HANDLING DURING RESAMPLING</h2>
<p>Invalid values in source pixels, either identified through a nodata value metadata set on the source band, a mask band, an alpha band will not be used during resampling.</p>
<p>The details of how it is taken into account depends on the resampling kernel:</p> <ul> <li>for nearest resampling, for each target pixel, one of the potential contributing source pixels is selected (in an implementation specific way). Its value is used as it, be it valid or invalid.</li> <li>for bilinear, cubic, cubicspline and lanczos, for each target pixel, the weights of contributing source pixels is set to zero to ignore them when they are masked. There is an extra specificity for cubic and lanczos: given that some of the weights in the kernel are negative, such strategy could lead to strong overshoot/undershoot when there is an alternance of valid and invalid pixels. Consequently, if any of the horizontal or vertical direction, if the maximum number of valid source pixels in each dimension is less than the radius of the resampling kernel, the target pixel is considered as nodata.</li> <li>for the other resampling methods, source pixels contributing to the target pixel are ignored if masked. Only the valid ones are taken into account. If there are none, the target pixel is considered as nodata.</li>
</ul><h2>MULTITHREADING</h2>
<p>Added in version 3.2.</p>

<p>The <i>GDAL_NUM_THREADS</i> configuration option can be set to <b>ALL_CPUS</b> or a integer value to specify the number of threads to use for overview computation.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>Functionality of this utility can be done from C with <i>GDALBuildOverviews()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Create overviews, embedded in the supplied TIFF file, with automatic computation of levels</h3> 
<pre>gdaladdo -r average abc.tif
</pre>
<h3>Example 2: Create overviews, embedded in the supplied TIFF file</h3> 
<pre>gdaladdo -r average abc.tif 2 4 8 16
</pre>
<h3>Example 3: Create an external compressed GeoTIFF overview file from the ERDAS .IMG file</h3> 
<pre>gdaladdo -ro --config COMPRESS_OVERVIEW=YES erdas.img 2 4 8 16
</pre>
<h3>Example 4: Create an external JPEG-compressed GeoTIFF overview file from a 3-band RGB dataset</h3>
<p>If the dataset is a writable GeoTIFF, you also need to add the <i>-ro</i> option to force the generation of external overview.</p> 
<pre>gdaladdo --config COMPRESS_OVERVIEW=JPEG --config PHOTOMETRIC_OVERVIEW=YCBCR
         --config INTERLEAVE_OVERVIEW=PIXEL rgb_dataset.ext 2 4 8 16
</pre>
<h3>Example 5: Create Erdas Imagine format overviews for the indicated JPEG file</h3> 
<pre>gdaladdo --config USE_RRD=YES airphoto.jpg 3 9 27 81
</pre>
<h3>Example 6: Create overviews for a specific subdataset</h3>
<p>For example, one of potentially many raster layers in a GeoPackage (the &quot;filename&quot; parameter must be driver prefix, filename and subdataset name, like e.g. shown by gdalinfo):</p> 
<pre>gdaladdo GPKG:file.gpkg:layer
</pre>
<h3>Example 7: Refresh overviews of a VRT file</h3>
<p>This is needed when for sources have been modified after the .vrt.ovr generation:</p> 
<pre>gdalbuildvrt my.vrt tile1.tif tile2.tif                          # create VRT
gdaladdo -r cubic my.vrt                                         # initial overview generation
touch tile1.tif                                                  # simulate update of one of the source tiles
gdaladdo --partial-refresh-from-source-timestamp -r cubic my.vrt # refresh overviews
</pre>
<h3>Example 8: Refresh overviews of a TIFF file</h3> 
<pre>gdalwarp -overwrite tile1.tif tile2.tif mosaic.tif                          # create mosaic
gdaladdo -r cubic mosaic.tif                                                # initial overview generation
touch tile1.tif                                                             # simulate update of one of the source tiles
gdalwarp tile1.tif mosaic.tif                                               # update mosaic
gdaladdo --partial-refresh-from-source-extent tile1.tif -r cubic mosaic.tif # refresh overviews
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
