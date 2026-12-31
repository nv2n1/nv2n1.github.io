---

title: "gdal_translate(1)"
name: "gdal_translate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_translate/"
description: "gdal_translate – Converts raster data between different formats."
---

<p>gdal_translate – Converts raster data between different formats.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal_translate [--help] [--long-usage] [--help-general]
                      [-ot Byte|Int8|[U]Int{16|32|64}|CInt{16|32}|[C]Float{32|64}]
                      [-if &lt;format&gt;]... [-of &lt;output_format&gt;] [--quiet]
                      [-b &lt;band&gt;]... [-mask &lt;mask&gt;] [-expand gray|rgb|rgba]
                      [[-strict]|[-not_strict]]
                      [-outsize &lt;xsize[%]|0&gt; &lt;ysize[%]|0&gt;] [-tr &lt;xres&gt; &lt;yres&gt;]
                      [-ovr &lt;level&gt;|AUTO|AUTO-&lt;n&gt;|NONE] [-sds]
                      [-r nearest,bilinear,cubic,cubicspline,lanczos,average,mode]
                      [[-scale [&lt;src_min&gt; &lt;src_max&gt; [&lt;dst_min&gt; &lt;dst_max&gt;]]]...|
                      [-scale_X [&lt;src_min&gt; &lt;src_max&gt; [&lt;dst_min&gt; &lt;dst_max&gt;]]]...|
                      [-unscale]]
                      [[-exponent &lt;value&gt;]|[-exponent_X &lt;value&gt;]...]
                      [-srcwin &lt;xoff&gt; &lt;yoff&gt; &lt;xsize&gt; &lt;ysize&gt;]
                      [-projwin &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;]
                      [-projwin_srs &lt;srs_def&gt;] [-epo] [-eco] [-a_srs &lt;srs_def&gt;]
                      [-a_coord_epoch &lt;epoch&gt;] [-a_ullr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;]
                      [-a_nodata &lt;value&gt;|none]
                      [-a_gt &lt;gt(0)&gt; &lt;gt(1)&gt; &lt;gt(2)&gt; &lt;gt(3)&gt; &lt;gt(4)&gt; &lt;gt(5)&gt;]
                      [-a_scale &lt;value&gt;] [-a_offset &lt;value&gt;] [-nogcp]
                      [-gcp &lt;pixel&gt; &lt;line&gt; &lt;easting&gt; &lt;northing&gt; [&lt;elevation&gt;]]...
                      [-colorinterp {red|green|blue|alpha|gray|undefined|pan|coastal|rededge|nir|swir|mwir|lwir|...},...]
                      [-colorinterp_X {red|green|blue|alpha|gray|undefined|pan|coastal|rededge|nir|swir|mwir|lwir|...}]...
                      [[-stats]|[-approx_stats]]
                      [-norat] [-noxmp] [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
                      [-mo &lt;NAME&gt;=&lt;VALUE&gt;]... [-dmo &lt;DOMAIN&gt;:&lt;KEY&gt;=&lt;VALUE&gt;]...
                      [-oo &lt;NAME&gt;=&lt;VALUE&gt;]...
                      &lt;input_file&gt; &lt;output_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdal_translate</b> utility can be used to convert raster data between different formats, potentially performing some operations like subsetting, resampling, and rescaling pixels in the process.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p>
<ul> <li><i>gdal raster convert</i> for format translation.</li> <li><i>gdal raster clip</i> for spatial subsetting.</li> <li><i>gdal raster nodata-to-alpha</i> to add an alpha channel from nodata values.</li> <li><i>gdal raster resize</i> for image resizing.</li> <li><i>gdal raster scale</i> to scale pixel values.</li> <li><i>gdal raster set-type</i> to change the band data type.</li>
</ul>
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
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output image bands to have a specific data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>-strict</b></dt> 
<dd>Enable strict mode. In this mode, GDAL will fail instead of silently performing operations that may lead to loss of information, such as data type conversions that cannot be exactly preserved. <p>The exact behavior of this option is driver-dependent. Most raster drivers use it to enforce strict preservation of the input data type and will report an error if the requested operation cannot be performed without data loss. See <i>Example 5</i>.</p> </dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Select an input band <b>band</b> for output. Bands are numbered from 1. Multiple <i>-b</i> switches may be used to select a set of input bands to write to the output file, or to reorder bands. <b>band</b> can also be set to &quot;mask,1&quot; (or just &quot;mask&quot;) to mean the mask band of the first band of the input dataset.</dd>
</dl><dl> 
<dt><b>-mask &lt;band&gt;</b></dt> 
<dd>Select an input band <b>band</b> to create output dataset mask band. Bands are numbered from 1. <b>band</b> can be set to &quot;none&quot; to avoid copying the global mask of the input dataset if it exists. Otherwise it is copied by default (&quot;auto&quot;), unless the mask is an alpha channel, or if it is explicitly used to be a regular band of the output dataset (&quot;-b mask&quot;). <b>band</b> can also be set to &quot;mask,1&quot; (or just &quot;mask&quot;) to mean the mask band of the 1st band of the input dataset.</dd>
</dl><dl> 
<dt><b>-expand gray|rgb|rgba</b></dt> 
<dd>To expose a dataset with 1 band with a color table as a dataset with 3 (RGB) or 4 (RGBA) bands. Useful for output drivers such as JPEG, JPEG2000, MrSID, ECW that don't support color indexed datasets. The 'gray' value enables to expand a dataset with a color table that only contains gray levels to a gray indexed dataset.</dd>
</dl><dl> 
<dt><b>-outsize &lt;xsize&gt;[%]|0 &lt;ysize&gt;[%]|0</b></dt> 
<dd>Set the size of the output file. Outsize is in pixels and lines unless '%' is attached in which case it is as a fraction of the input image size. If one of the 2 values is set to 0, its value will be determined from the other one, while maintaining the aspect ratio of the source dataset.</dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt;</b></dt> 
<dd>Set target resolution. The values must be expressed in georeferenced units. Both must be positive values. This is mutually exclusive with <i>-outsize</i>, <i>-a_ullr</i>, and <i>-a_gt</i>.</dd>
</dl><dl> 
<dt><b>-ovr {&lt;level&gt;|AUTO|AUTO-&lt;n&gt;|NONE}</b></dt> 
<dd>Added in version 3.6.  <p>To specify which overview level of source file must be used. The default choice, AUTO, will select the overview level whose resolution is the closest to the target resolution. Specify an integer value (0-based, i.e. 0=1st overview level) to select a particular level. Specify AUTO-n where n is an integer greater or equal to 1, to select an overview level below the AUTO one. Or specify NONE to force the base resolution to be used (can be useful if overviews have been generated with a low quality resampling method, and a higher quality resampling method is specified with <i>-r</i>.)</p> <p>When <i>-ovr</i> is specified as an integer value, and neither <i>-outsize</i> nor <i>-tr</i> is specified, the size of the overview will be used as the output size.</p> <p>When <i>-ovr</i> is specified, values of <i>-srcwin</i> should be expressed as pixel offset and size of the full resolution source dataset. Similarly when using <i>-outsize</i> with percentage values, they refer to the size of the full resolution source dataset.</p> </dd>
</dl><dl> 
<dt><b>-r {nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode}</b></dt> 
<dd>Select a resampling algorithm. <p><b>nearest</b> (default) applies a nearest neighbour (simple sampling) resampler</p> <p><b>average</b> computes the average of all non-NODATA contributing pixels. Starting with GDAL 3.1, this is a weighted average taking into account properly the weight of source pixels not contributing fully to the target pixel.</p> <p><b>rms</b> computes the root mean squared / quadratic mean of all non-NODATA contributing pixels (GDAL &gt;= 3.3)</p> <p><b>bilinear</b> applies a bilinear convolution kernel.</p> <p><b>cubic</b> applies a cubic convolution kernel.</p> <p><b>cubicspline</b> applies a B-Spline convolution kernel.</p> <p><b>lanczos</b> applies a Lanczos windowed sinc convolution kernel.</p> <p><b>mode</b> selects the value which appears most often of all the sampled points.</p> </dd>
</dl><dl> 
<dt><b>-scale [&lt;src_min&gt; &lt;src_max&gt; [&lt;dst_min&gt; &lt;dst_max&gt;]]</b></dt> 
<dd>Rescale the input pixels values from the range <b>src_min</b> to <b>src_max</b> to the range <b>dst_min</b> to <b>dst_max</b>. If omitted the output range is from the minimum value to the maximum value allowed for integer data types (for example from 0 to 255 for Byte output) or from 0 to 1 for floating-point data types. If omitted the input range is automatically computed from the source dataset, in its whole (not just the window of interest potentially specified with <i>-srcwin</i> or <i>-projwin</i>). This may be a slow operation on a large source dataset, and if using it multiple times for several gdal_translate invocation, it might be beneficial to call <b>gdalinfo -stats {source_dataset}</b> priorly to precompute statistics, for formats that support serializing statistics computations (GeoTIFF, VRT...) Note that the values specified after <i>-scale</i> are only used to compute a scale and offset to apply to the input raster values. In particular, <b>src_min</b> and <b>src_max</b> are not used to clip input values unless <i>-exponent</i> is also specified. Instead of being clipped, source values that are outside the range of <b>src_min</b> and <b>src_max</b> will be scaled to values outside the range of <b>dst_min</b> and <b>dst_max</b>. If clipping without exponential scaling is desired, <b>-exponent 1</b> can be used. <i>-scale</i> can be repeated several times (if specified only once, it also applies to all bands of the output dataset), so as to specify per band parameters. It is also possible to use the <b>-scale_bn</b> syntax where bn is a band number (e.g. <b>-scale_2</b> for the 2nd band of the output dataset) to specify the parameters of one or several specific bands.</dd>
</dl><dl> 
<dt><b>-exponent &lt;exp_val&gt;</b></dt> 
<dd>Apply non-linear scaling with a power function. <b>exp_val</b> is the exponent of the power function (must be positive). This option must be used with the <i>-scale</i> option. If specified only once, <i>-exponent</i> applies to all bands of the output image. It can be repeated several times so as to specify per band parameters. It is also possible to use the <b>-exponent_bn</b> syntax where bn is a band number (e.g. <b>-exponent_2</b> for the 2nd band of the output dataset) to specify the parameters of one or several specific bands. <p>The scaled value <b>Dst</b> is calculated from the source value <b>Src</b> with the following formula:</p> <p> <br/> {Dst} = \left( {Dst}_{max} - {Dst}_{min} \right) \times \operatorname{max} \left( 0, \operatorname{min} \left( 1, \left( \frac{{Src} - {Src}_{min}}{{Src}_{max}-{Src}_{min}} \right)^{exp\_val} \right) \right) + {Dst}_{min}</p>   </dd>
</dl><dl> 
<dt><b>-unscale</b></dt> 
<dd>Apply the scale/offset metadata for the bands to convert linearly-scaled values to unscaled values. It is also often necessary to reset the output datatype with the <i>-ot</i> switch. The unscaled value is computed from the scaled raw value with the following formula: <p> <br/> {unscaled\_value} = {scaled\_value} * {scale} + {offset}</p>   </dd>
</dl><dl> 
<dt><b>-srcwin &lt;xoff&gt; &lt;yoff&gt; &lt;xsize&gt; &lt;ysize&gt;</b></dt> 
<dd>Selects a subwindow from the source image for copying based on pixel/line location. Pixel/line offsets (<b>xoff</b> and <b>yoff</b>) are measured from the left and top of the image. If the subwindow extends beyond the bounds of the source dataset, output pixels will be written with a value of zero, unless a NoData value is defined either in the source dataset or by <i>-a_nodata</i>. Alternatively, <b>gdal_translate</b> can issue an error in this case if so directed by options <i>-epo</i> or <i>-eco</i>.</dd>
</dl><dl> 
<dt><b>-projwin &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>Selects a subwindow from the source image for copying (like <i>-srcwin</i>) but with the corners given in georeferenced coordinates (by default expressed in the SRS of the dataset. Can be changed with <i>-projwin_srs</i>). If the subwindow extends beyond the bounds of the source dataset, output pixels will be written with a value of zero, unless a NoData value is defined either in the source dataset or by <i>-a_nodata</i>. Alternatively, <b>gdal_translate</b> can issue an error in this case if so directed by options <i>-epo</i> or <i>-eco</i>. <p><b>NOTE:</b></p> </dd>
</dl> <p>Beginning with GDAL 3.11, the extent described by <i>-projwin</i> will be transformed into the dataset SRS and used to select a subwindow. Before GDAL 3.11, only the two corner points were transformed into the dataset SRS, and these two transformed points were used to define an extent in the dataset SRS. Depending on the SRS involved, the subwindow selected in GDAL 3.11 may be substantially larger than in previous versions.</p><p><b>NOTE:</b></p> <p>When using nearest-neighbor resampling, the window specified by <i>-projwin</i> is expanded (rounded, for GDAL &lt; 3.11) if necessary to match input pixel boundaries. For other resampling algorithms, the window is not modified.</p><dl> 
<dt><b>-projwin_srs &lt;srs_def&gt;</b></dt> 
<dd>Specifies the SRS in which to interpret the coordinates given with <i>-projwin</i>. The &lt;srs_def&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. <p><b>WARNING:</b></p> </dd>
</dl> <p>This does not cause reprojection of the dataset to the specified SRS.</p><dl> 
<dt><b>-epo</b></dt> 
<dd>(Error when Partially Outside) If this option is set, <i>-srcwin</i> or <i>-projwin</i> values that falls partially outside the source raster extent will be considered as an error. The default behavior is to accept such requests.</dd>
</dl><dl> 
<dt><b>-eco</b></dt> 
<dd>(Error when Completely Outside) Same as <i>-epo</i>, except that the criterion for erroring out is when the request falls completely outside the source raster extent.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Override the projection for the output file. Can be used with <i>-a_ullr</i> or <i>-a_gt</i> to specify the extent in this projection. <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>No reprojection is done.</p><dl> 
<dt><b>-a_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Assign a coordinate epoch, linked with the output SRS. Useful when the output SRS is a dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-a_scale &lt;value&gt;</b></dt> 
<dd>Set band scaling value. No modification of pixel values is done. Note that the <i>-unscale</i> does not take into account <i>-a_scale</i>. You may for example specify <b>-scale 0 1 &lt;offset&gt; &lt;offset+scale&gt;</b> to apply a (offset, scale) tuple, for the equivalent of the 2 steps: <b>gdal_translate input.tif tmp.vrt -a_scale scale -a_offset offset</b> followed by <b>gdal_translate tmp.vrt output.tif -unscale</b></dd>
</dl><dl> 
<dt><b>-a_offset &lt;value&gt;</b></dt> 
<dd>Set band offset value. No modification of pixel values is done. Note that the <i>-unscale</i> does not take into account <i>-a_offset</i>. You may for example specify <b>-scale 0 1 &lt;offset&gt; &lt;offset+scale&gt;</b> to apply a (offset, scale) tuple, for the equivalent of the 2 steps: <b>gdal_translate input.tif tmp.vrt -a_scale scale -a_offset offset</b> followed by <b>gdal_translate tmp.vrt output.tif -unscale</b></dd>
</dl><dl> 
<dt><b>-a_ullr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>Assign/override the georeferenced bounds of the output file. This assigns georeferenced bounds to the output file, ignoring what would have been derived from the source file. So this does not cause reprojection to the specified SRS. This is mutually exclusive with <i>-a_gt</i></dd>
</dl><dl> 
<dt><b>-a_gt &lt;gt(0)&gt; &lt;<a href="/docs/linux/man/1-gt/">gt</a>(1)&gt; &lt;gt(2)&gt; &lt;gt(3)&gt; &lt;gt(4)&gt; &lt;gt(5)&gt;</b></dt> 
<dd>Assign/override the geotransform of the output file. This assigns the geotransform to the output file, ignoring what would have been derived from the source file. So this does not cause reprojection to the specified SRS. See <i>Geotransform Tutorial</i>. This is mutually exclusive with <i>-a_ullr</i> <p>Added in version 3.8.</p>  </dd>
</dl><dl> 
<dt><b>-a_nodata &lt;value&gt;</b></dt> 
<dd>Assign a specified nodata value to output bands. It can be set to <b>none</b> to avoid setting a nodata value to the output file if one exists for the source file. Note that, if the input dataset has a nodata value, this does not cause pixel values that are equal to that nodata value to be changed to the value specified with this option.</dd>
</dl><dl> 
<dt><b>-colorinterp_X &lt;red|green|blue|alpha|gray|undefined|pan|coastal|rededge|nir|swir|mwir|lwir|...&gt;</b></dt> 
<dd>Override the color interpretation of band X (where X is a valid band number, starting at 1)</dd>
</dl><dl> 
<dt><b>-colorinterp {red|green|blue|alpha|gray|undefined|pan|coastal|rededge|nir|swir|mwir|lwir|...},...</b></dt> 
<dd>Override the color interpretation of all specified bands. For example -colorinterp red,green,blue,alpha for a 4 band output dataset.</dd>
</dl><dl> 
<dt><b>-mo &lt;META-TAG&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Passes a metadata key and value to set on the output dataset if possible.</dd>
</dl><dl> 
<dt><b>-dmo DOMAIN:META-TAG=VALUE</b></dt> 
<dd>Passes a metadata key and value in specified domain to set on the output dataset if possible. <p>Added in version 3.9.</p>  </dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> <p>In addition to the driver-specific creation options, gdal_translate (and <i>GDALTranslate()</i> and <i>GDALCreateCopy()</i>) recognize the following options:</p> </dd>
</dl> <ul> <li><b>APPEND_SUBDATASET=[YES​/​NO]: </b> Defaults to <b>NO</b>. <p>Can be specified to YES to avoid prior destruction of existing dataset, for drivers that support adding several subdatasets (e.g. GTIFF, NITF)</p> </li> <li><b>COPY_SRC_MDD=[AUTO​/​YES​/​NO]: </b> (GDAL &gt;= 3.8) Defaults to <b>AUTO</b>. <p>Defines if metadata domains of the source dataset should be copied to the destination dataset. In the default AUTO mode, only &quot;safe&quot; domains will be copied, which include the default metadata domain (some drivers may include other domains such as IMD, RPC, GEOLOCATION). When setting YES, all domains will be copied (but a few reserved ones like IMAGE_STRUCTURE or DERIVED_SUBDATASETS). Currently only recognized by the GTiff, COG, VRT, PNG and JPEG drivers.</p> <p>When setting NO, no source metadata will be copied.</p> </li> <li><b>SRC_MDD=&lt;domain_name&gt;: </b> (GDAL &gt;= 3.8) <p>Defines which source metadata domain should be copied. This option restricts the list of source metadata domains to be copied (it implies COPY_SRC_MDD=YES if it is not set). This option may be specified as many times as they are source domains. The default metadata domain is the empty string &quot;&quot; (&quot;_DEFAULT_&quot;) may also be used when empty string is not practical). Currently only recognized by the GTiff, COG, VRT, PNG and JPEG drivers.</p> </li>
</ul>
<dl> 
<dt><b>-nogcp</b></dt> 
<dd>Do not copy the GCPs in the source dataset to the output dataset.</dd>
</dl><dl> 
<dt><b>-gcp &lt;pixel&gt; &lt;line&gt; &lt;easting&gt; &lt;northing&gt; [&lt;elevation&gt;]</b></dt> 
<dd>Add the indicated ground control point to the output dataset. This option may be provided multiple times to provide a set of GCPs.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>Suppress progress monitor and other non-error output.</dd>
</dl><dl> 
<dt><b>-sds</b></dt> 
<dd>Copy all subdatasets of this file to individual output files. Use with formats like HDF that have subdatasets.</dd>
</dl><dl> 
<dt><b>-stats</b></dt> 
<dd>Force (re)computation of statistics.</dd>
</dl><dl> 
<dt><b>-norat</b></dt> 
<dd>Do not copy source RAT into destination dataset.</dd>
</dl><dl> 
<dt><b>-noxmp</b></dt> 
<dd>Do not copy the XMP metadata in the source dataset to the output dataset when driver is able to copy it. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific)</dd>
</dl><dl> 
<dt><b>&lt;src_dataset&gt;</b></dt> 
<dd>The source dataset name. It can be either file name, URL of data source or subdataset name for multi-dataset files.</dd>
</dl><dl> 
<dt><b>&lt;dst_dataset&gt;</b></dt> 
<dd>The destination file name.</dd>
</dl><h2>NODATA / SOURCE VALIDITY MASK HANDLING DURING RESAMPLING</h2>
<p>Masked values, either identified through a nodata value metadata set on the source band, a mask band, an alpha band will not be used during resampling (when using <i>-outsize</i> or <i>-tr</i>).</p>
<p>The details of how it is taken into account depends on the resampling kernel:</p> <ul> <li>for nearest resampling, for each target pixel, one of the potential contributing source pixels is selected (in an implementation specific way). Its value is used as it, be it valid or invalid.</li> <li>for bilinear, cubic, cubicspline and lanczos, for each target pixel, the weights of contributing source pixels is set to zero to ignore them when they are masked. There is an extra specificity for cubic and lanczos: given that some of the weights in the kernel are negative, such strategy could lead to strong overshoot/undershoot when there is an alternance of valid and invalid pixels. Consequently, if any of the horizontal or vertical direction, if the maximum number of valid source pixels in each dimension is less than the radius of the resampling kernel, the target pixel is considered as nodata.</li> <li>for the other resampling methods, source pixels contributing to the target pixel are ignored if masked. Only the valid ones are taken into account. If there are none, the target pixel is considered as nodata.</li>
</ul><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALTranslate()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Creating a tiled GeoTIFF</h3> 
<pre>gdal_translate -of GTiff -co &quot;TILED=YES&quot; utm.tif utm_tiled.tif
</pre>
<h3>Example 2: Creating a JPEG-compressed TIFF with internal mask from a RGBA dataset</h3> 
<pre>gdal_translate rgba.tif withmask.tif -b 1 -b 2 -b 3 -mask 4 -co COMPRESS=JPEG \
  -co PHOTOMETRIC=YCBCR --config GDAL_TIFF_INTERNAL_MASK YES
</pre>
<h3>Example 3: Creating a RGBA dataset from a RGB dataset with a mask</h3> 
<pre>gdal_translate withmask.tif rgba.tif -b 1 -b 2 -b 3 -b mask
</pre>
<h3>Example 4: Subsetting using -projwin and -outsize</h3> 
<pre>gdal_translate -projwin -20037500 10037500 0 0 -outsize 100 100 frmt_wms_googlemaps_tms.xml junk.png
</pre>
<h3>Example 5: Use of strict mode with unsupported data type</h3> 
<pre>$ gdal_create test.tif -bands 3 -ot Int16 -outsize 1 1
$ gdal_translate -strict test.tif test.webp
ERROR 6: WEBP driver doesn't support data type Int16.
Only UInt8 bands supported.
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
