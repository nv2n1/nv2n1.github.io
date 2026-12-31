---

title: "gdalwarp(1)"
name: "gdalwarp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalwarp/"
description: "gdalwarp – Image reprojection and warping utility."
---

<p>gdalwarp – Image reprojection and warping utility.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdalwarp [--help] [--long-usage] [--help-general]
                [--quiet] [-overwrite] [-of &lt;output_format&gt;]
                [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-s_srs &lt;srs_def&gt;] [-t_srs &lt;srs_def&gt;]
                [[-srcalpha]|[-nosrcalpha]]
                [-dstalpha] [-tr &lt;xres&gt; &lt;yres&gt;|square] [-ts &lt;width&gt; &lt;height&gt;]
                [-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;] [-te_srs &lt;srs_def&gt;]
                [-r near|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum]
                [-ot Byte|Int8|[U]Int{16|32|64}|CInt{16|32}|[C]Float{32|64}]
                &lt;src_dataset_name&gt;... &lt;dst_dataset_name&gt;
Advanced options:
                [-wo &lt;NAME&gt;=&lt;VALUE&gt;]... [-multi] [-s_coord_epoch &lt;epoch&gt;]
                [-t_coord_epoch &lt;epoch&gt;] [-ct &lt;string&gt;]
                [[-tps]|[-rpc]|[-geoloc]]
                [-order &lt;1|2|3&gt;] [-refine_gcps &lt;tolerance&gt; [&lt;minimum_gcps&gt;]]
                [-to &lt;NAME&gt;=&lt;VALUE&gt;]... [-et &lt;err_threshold&gt;]
                [-wm &lt;memory_in_mb&gt;] [-srcnodata "&lt;value&gt;[ &lt;value&gt;]..."]
                [-dstnodata "&lt;value&gt;[ &lt;value&gt;]..."] [-tap]
                [-wt Byte|Int8|[U]Int{16|32|64}|CInt{16|32}|[C]Float{32|64}]
                [-cutline &lt;datasource&gt;|&lt;WKT&gt;] [-cutline_srs &lt;srs_def&gt;]
                [-cwhere &lt;expression&gt;]
                [[-cl &lt;layername&gt;]|[-csql &lt;query&gt;]]
                [-cblend &lt;distance&gt;] [-crop_to_cutline] [-nomd]
                [-cvmd &lt;meta_conflict_value&gt;] [-setci] [-oo &lt;NAME&gt;=&lt;VALUE&gt;]...
                [-doo &lt;NAME&gt;=&lt;VALUE&gt;]... [-ovr &lt;level&gt;|AUTO|AUTO-&lt;n&gt;|NONE]
                [[-vshift]|[-novshiftgrid]]
                [-if &lt;format&gt;]... [-srcband &lt;band&gt;]... [-dstband &lt;band&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdalwarp</b> utility is an image mosaicing, reprojection and warping utility. The program can reproject to any supported projection, and can also apply GCPs stored with the image if the image is &quot;raw&quot; with control information.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p>
<ul> <li><i>gdal raster reproject</i> for reprojection</li> <li><i>gdal raster update</i> to update the content of a raster with another one</li>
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
<dt><b>-b &lt;n&gt;</b></dt> 

</dl><dl> 
<dt><b>-srcband &lt;n&gt;</b></dt> 
<dd>Added in version 3.7.  <p>Specify an input band number to warp (between 1 and the number of bands of the source dataset).</p> <p>This option is used to warp a subset of the input bands. All input bands are used when it is not specified.</p> <p>This option may be repeated multiple times to select several input bands. The order in which bands are specified will be the order in which they appear in the output dataset (unless <i>-dstband</i> is specified).</p> <p>The alpha band should not be specified in the list, as it will be automatically retrieved (unless <i>-nosrcalpha</i> is specified).</p> <p>The following invocation will warp an input datasets with bands ordered as Blue, Green, Red, NearInfraRed in an output dataset with bands ordered as Red, Green, Blue.</p> </dd>
</dl> 
<pre>gdalwarp in_bgrn.tif out_rgb.tif -b 3 -b 2 -b 1 -overwrite
</pre>
<dl> 
<dt><b>-dstband &lt;n&gt;</b></dt> 
<dd>Added in version 3.7.  <p>Specify the output band number in which to warp. In practice, this option is only useful when updating an existing dataset, e.g to warp one band at at time.</p> </dd>
</dl> 
<pre>gdal_create -if in_red.tif -bands 3 out_rgb.tif
gdalwarp in_red.tif out_rgb.tif -srcband 1 -dstband 1
gdalwarp in_green.tif out_rgb.tif -srcband 1 -dstband 2
gdalwarp in_blue.tif out_rgb.tif -srcband 1 -dstband 3
</pre>
<p>If <i>-srcband</i> is specified, there must be as many occurrences of <i>-dstband</i> as there are of <i>-srcband</i>.</p>
<p>The output alpha band should not be specified, as it will be automatically created if the input dataset has an alpha band, or if <i>-dstalpha</i> is specified.</p>
<p>If <i>-dstband</i> is not specified, then <b>-dstband 1 -dstband 2 ... -dstband N</b> is assumed where N is the number of input bands (specified explicitly either with <i>-srcband</i> or implicitly)</p><dl> 
<dt><b>-s_srs &lt;srs def&gt;</b></dt> 
<dd>Set source spatial reference. If not specified the SRS found in the input dataset will be used. <p>The coordinate reference systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p>If the SRS has an explicit vertical datum that points to a geoid grid, and the input dataset is a single band dataset, a vertical correction will be applied to the values of the dataset.</p> </dd>
</dl><dl> 
<dt><b>-s_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Assign a coordinate epoch, linked with the source SRS. Useful when the source SRS is a dynamic CRS. Only taken into account if <i>-s_srs</i> is used.</p> <p>Before PROJ 9.4, <i>-s_coord_epoch</i> and <i>-t_coord_epoch</i> were mutually exclusive, due to lack of support for transformations between two dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-t_srs &lt;srs_def&gt;</b></dt> 
<dd>Set target spatial reference. <p>A source SRS must be available for reprojection to occur. The source SRS will be by default the one found in the input dataset when it is available, or as overridden by the user with <i>-s_srs</i></p> <p>The coordinate reference systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p>If the SRS has an explicit vertical datum that points to a geoid grid, and the input dataset is a single band dataset, a vertical correction will be applied to the values of the dataset.</p> </dd>
</dl><dl> 
<dt><b>-t_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Assign a coordinate epoch, linked with the target SRS. Useful when the target SRS is a dynamic CRS. Only taken into account if <i>-t_srs</i> is used.</p> <p>Before PROJ 9.4, <i>-s_coord_epoch</i> and <i>-t_coord_epoch</i> were mutually exclusive, due to lack of support for transformations between two dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>-ct &lt;string&gt;</b></dt> 
<dd>A PROJ string (single step operation or multiple step string starting with +proj=pipeline), a WKT2 string describing a CoordinateOperation, or a <i>urn:ogc:def:coordinateOperation:EPSG::XXXX</i> URN overriding the default transformation from the source to the target CRS. <p>It must take into account the axis order of the source and target CRS, that is typically include a <b>step proj=axisswap order=2,1</b> at the beginning of the pipeline if the source CRS has northing/easting axis order, and/or at the end of the pipeline if the target CRS has northing/easting axis order.</p> <p>When creating a new output file, using <i>-t_srs</i> is still necessary to have the target CRS written in the metadata of the output file, but the parameters of the CoordinateOperation will override those of the standard transformation.</p> <p>Added in version 3.0.</p>  </dd>
</dl><dl> 
<dt><b>-to &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Set a transformer option suitable to pass to <i>GDALCreateGenImgProjTransformer2()</i>. See <i>GDALCreateRPCTransformerV2()</i> for RPC specific options.</dd>
</dl><dl> 
<dt><b>-vshift</b></dt> 
<dd>Force the use of vertical shift. This option is generally not necessary, except when using an explicit coordinate transformation (<i>-ct</i>), and not specifying an explicit source and target SRS. <p>Added in version 3.4.</p>  </dd>
</dl><dl> 
<dt><b>-novshift</b></dt> 
<dd>Disable the use of vertical shift when one of the source or target SRS has an explicit vertical datum, and the input dataset is a single band dataset. <p><b>NOTE:</b></p> </dd>
</dl> <p>this option was named <b>-novshiftgrid</b> until GDAL 3.3.</p><p>Added in version 3.4.</p>
<dl> 
<dt><b>-order &lt;n&gt;</b></dt> 
<dd>order of polynomial used for warping (1 to 3). The default is to select a polynomial order based on the number of GCPs.</dd>
</dl><dl> 
<dt><b>-tps</b></dt> 
<dd>Force use of Thin Plate Spline transformer based on available GCPs. <p><b>WARNING:</b></p> </dd>
</dl> <p>Using a Thin Plate Spline transformer with more than a few thousand GCPs requires significant RAM usage (at least <b>numGCPs</b> * <b>numGCPs</b> * 8 bytes) and processing time.</p><dl> 
<dt><b>-rpc</b></dt> 
<dd>Force use of RPCs.</dd>
</dl><dl> 
<dt><b>-geoloc</b></dt> 
<dd>Force use of Geolocation Arrays.</dd>
</dl><dl> 
<dt><b>-et &lt;err_threshold&gt;</b></dt> 
<dd>Error threshold for transformation approximation, expressed as a number of source pixels. Defaults to 0.125 pixels unless the <b>RPC_DEM</b> transformer option is specified, in which case an exact transformer, i.e. <b>err_threshold=0</b>, will be used.</dd>
</dl><dl> 
<dt><b>-refine_gcps &lt;tolerance&gt; [&lt;minimum_gcps&gt;]</b></dt> 
<dd>Refines the GCPs by automatically eliminating outliers. Outliers will be eliminated until minimum_gcps are left or when no outliers can be detected. The tolerance is passed to adjust when a GCP will be eliminated. Note that GCP refinement only works with polynomial interpolation. The tolerance is in pixel units if no projection is available, otherwise it is in SRS units. If minimum_gcps is not provided, the minimum GCPs according to the polynomial model is used.</dd>
</dl><dl> 
<dt><b>-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents of output file to be created (in target SRS by default, or in the SRS specified with <i>-te_srs</i>)</dd>
</dl><dl> 
<dt><b>-te_srs &lt;srs_def&gt;</b></dt> 
<dd>Specifies the SRS in which to interpret the coordinates given with -te. The &lt;srs_def&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. This must not be confused with -t_srs which is the target SRS of the output dataset. <i>-te_srs</i> is a convenience e.g. when knowing the output coordinates in a geodetic long/lat SRS, but still wanting a result in a projected coordinate system.</dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt; | -tr square</b></dt> 
<dd>Set output file resolution (in target georeferenced units). <p>If not specified (or not deduced from -te and -ts), gdalwarp will, in the general case, generate an output raster with xres=yres.</p> <p>Starting with GDAL 3.7, if neither <i>-tr</i> nor <i>-ts</i> are specified, that no reprojection is involved (including taking into account geolocation arrays or RPC), the resolution of the source file(s) will be preserved (in previous version, an output raster with xres=yres was always generated). It is possible to ask square pixels to still be generated, by specifying <b>square</b> as the value for <i>-tr</i>.</p> </dd>
</dl><dl> 
<dt><b>-tap</b></dt> 
<dd>(target aligned pixels) align the coordinates of the extent of the output file to the values of the <i>-tr</i>, such that the aligned extent includes the minimum extent (edges lines/columns that are detected as blank, before actual warping, will be removed starting with GDAL 3.8). Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values. It does not necessarily mean that the output grid aligns with the input grid.</dd>
</dl><dl> 
<dt><b>-ts &lt;width&gt; &lt;height&gt;</b></dt> 
<dd>Set output file size in pixels and lines. If width or height is set to 0, the other dimension will be guessed from the computed resolution. Note that <i>-ts</i> cannot be used with <i>-tr</i></dd>
</dl><dl> 
<dt><b>-ovr &lt;level&gt;|AUTO|AUTO-&lt;n&gt;|NONE</b></dt> 
<dd>To specify which overview level of source files must be used. The default choice, AUTO, will select the overview level whose resolution is the closest to the target resolution. Specify an integer value (0-based, i.e. 0=1st overview level) to select a particular level. Specify AUTO-n where n is an integer greater or equal to 1, to select an overview level below the AUTO one. Or specify NONE to force the base resolution to be used (can be useful if overviews have been generated with a low quality resampling method, and the warping is done using a higher quality resampling method).</dd>
</dl><dl> 
<dt><b>-wo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Set a warp option. The <i>GDALWarpOptions::papszWarpOptions</i> docs show all options. Multiple <i>-wo</i> options may be listed.</dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output image bands to have a specific data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>-wt &lt;type&gt;</b></dt> 
<dd>Working pixel data type. The data type of pixels in the source image and destination image buffers.</dd>
</dl><dl> 
<dt><b>-r &lt;resampling_method&gt;</b></dt> 
<dd>Resampling method to use. Available methods are: <p><b>near</b>: nearest neighbour resampling (default for non-COG drivers, fastest algorithm, worst interpolation quality).</p> <p><b>bilinear</b>: bilinear resampling.</p> <p><b>cubic</b>: cubic resampling (default for COG driver).</p> <p><b>cubicspline</b>: cubic spline resampling.</p> <p><b>lanczos</b>: Lanczos windowed sinc resampling.</p> <p><b>average</b>: average resampling, computes the weighted average of all non-NODATA contributing pixels.</p> <p><b>rms</b> root mean square / quadratic mean of all non-NODATA contributing pixels (GDAL &gt;= 3.3)</p> <p><b>mode</b>: mode resampling, selects the value which appears most often of all the sampled points. In the case of ties, the first value identified as the mode will be selected.</p> <p><b>max</b>: maximum resampling, selects the maximum value from all non-NODATA contributing pixels.</p> <p><b>min</b>: minimum resampling, selects the minimum value from all non-NODATA contributing pixels.</p> <p><b>med</b>: median resampling, selects the median value of all non-NODATA contributing pixels.</p> <p><b>q1</b>: first quartile resampling, selects the first quartile value of all non-NODATA contributing pixels.</p> <p><b>q3</b>: third quartile resampling, selects the third quartile value of all non-NODATA contributing pixels.</p> <p><b>sum</b>: compute the weighted sum of all non-NODATA contributing pixels (since GDAL 3.1)</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>When downsampling is performed (use of <i>-tr</i> or <i>-ts</i>), existing overviews (either internal/implicit or external ones) on the source image will be used by default by selecting the closest overview to the desired output resolution. The resampling method used to create those overviews is generally not the one you specify through the <i>-r</i> option. Some formats, like JPEG2000, can contain significant outliers due to how wavelet compression works. It might thus be useful in those situations to use the <i>-ovr</i> <b>NONE</b> option to prevent existing overviews to be used.</p><dl> 
<dt><b>-srcnodata &quot;&lt;value&gt;[ &lt;value&gt;]...&quot;</b></dt> 
<dd>Set nodata masking values for input bands (different values can be supplied for each band). If more than one value is supplied all values should be quoted to keep them together as a single operating system argument. Masked values will not be used in interpolation (details given in <i>Nodata / source validity mask handling</i>) <p>Use a value of <b>None</b> to ignore intrinsic nodata settings on the source dataset.</p> <p>When this option is set to a non-<b>None</b> value, it causes the <b>UNIFIED_SRC_NODATA</b> warping option (see <i>GDALWarpOptions::papszWarpOptions</i>) to be set to <b>YES</b>, if it is not explicitly set.</p> <p>If <b>-srcnodata</b> is not explicitly set, but the source dataset has nodata values, they will be taken into account, with <b>UNIFIED_SRC_NODATA</b> at <b>PARTIAL</b> by default.</p> </dd>
</dl><dl> 
<dt><b>-dstnodata &quot;&lt;value&gt;[ &lt;value&gt;]...&quot;</b></dt> 
<dd>Set nodata values for output bands (different values can be supplied for each band). If more than one value is supplied all values should be quoted to keep them together as a single operating system argument. New files will be initialized to this value and if possible the nodata value will be recorded in the output file. Use a value of <b>None</b> to ensure that nodata is not defined. If this argument is not used then nodata values will be copied from the source dataset.</dd>
</dl><dl> 
<dt><b>-srcalpha</b></dt> 
<dd>Force the last band of a source image to be considered as a source alpha band.</dd>
</dl><dl> 
<dt><b>-nosrcalpha</b></dt> 
<dd>Prevent the alpha band of a source image to be considered as such (it will be warped as a regular band)</dd>
</dl><dl> 
<dt><b>-dstalpha</b></dt> 
<dd>Create an output alpha band to identify nodata (unset/transparent) pixels.</dd>
</dl><dl> 
<dt><b>-wm &lt;memory_in_mb&gt;</b></dt> 
<dd>Set the amount of memory that the warp API is allowed to use for caching. Defaults to 64 MB. Since GDAL 3.10, the value can be specified either as a fixed amount of memory (e.g., <b>-wm 200MB</b>, <b>-wm 1G</b>) or as a percentage of usable RAM (<b>-wm 10%</b>). In earlier versions, or if a unit is not specified, the value is interpreted as being in megabytes if the value is less than 10000. For values &gt;=10000, it is interpreted as bytes. <p>The warper will total up the memory required to hold the input and output image arrays and any auxiliary masking arrays and if they are larger than the &quot;warp memory&quot; allowed it will subdivide the chunk into smaller chunks and try again.</p> <p>If the -wm value is very small there is some extra overhead in doing many small chunks so setting it larger is better but it is a matter of diminishing returns.</p> </dd>
</dl><dl> 
<dt><b>-multi</b></dt> 
<dd>Use multithreaded warping implementation. Two threads will be used to process chunks of image and perform input/output operation simultaneously. Note that computation is not multithreaded itself. To do that, you can use the <i>-wo</i> NUM_THREADS=val/ALL_CPUS option, which can be combined with <i>-multi</i></dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-cutline &lt;datasource&gt;|&lt;WKT&gt;</b></dt> 
<dd>Enable use of a blend cutline from the name of a vector dataset. Starting with GDAL 3.9, a WKT geometry string starting with POLYGON or MULTIPOLYGON can also be specified.</dd>
</dl><dl> 
<dt><b>-cutline_srs &lt;srs_def&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Sets or overrides the SRS of the cutline.</p> </dd>
</dl><dl> 
<dt><b>-cl &lt;layername&gt;</b></dt> 
<dd>Select the named layer from the cutline datasource.</dd>
</dl><dl> 
<dt><b>-cwhere &lt;expression&gt;</b></dt> 
<dd>Restrict desired cutline features based on attribute query.</dd>
</dl><dl> 
<dt><b>-csql &lt;query&gt;</b></dt> 
<dd>Select cutline features using an SQL query instead of from a layer with <i>-cl</i>.</dd>
</dl><dl> 
<dt><b>-cblend &lt;distance&gt;</b></dt> 
<dd>Set a blend distance to use to blend over cutlines (in pixels).</dd>
</dl><dl> 
<dt><b>-crop_to_cutline</b></dt> 
<dd>Crop the extent of the target dataset to the extent of the cutline.</dd>
</dl><dl> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite the target dataset if it already exists. Overwriting must be understood here as deleting and recreating the file from scratch. Note that if this option is <i>not</i> specified and the output file already exists, it will be updated in place.</dd>
</dl><dl> 
<dt><b>-nomd</b></dt> 
<dd>Do not copy metadata. Without this option, dataset and band metadata (as well as some band information) will be copied from the first source dataset. Items that differ between source datasets will be set to * (see <i>-cvmd</i> option).</dd>
</dl><dl> 
<dt><b>-cvmd &lt;meta_conflict_value&gt;</b></dt> 
<dd>Value to set metadata items that conflict between source datasets (default is &quot;*&quot;). Use &quot;&quot; to remove conflicting items.</dd>
</dl><dl> 
<dt><b>-setci</b></dt> 
<dd>Set the color interpretation of the bands of the target dataset from the source dataset.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific)</dd>
</dl><dl> 
<dt><b>-doo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Output dataset open option (format specific)</dd>
</dl><dl> 
<dt><b>&lt;src_dataset_name&gt;</b></dt> 
<dd>The source file name(s).</dd>
</dl><dl> 
<dt><b>&lt;dst_dataset_name&gt;</b></dt> 
<dd>The destination file name.</dd>
</dl><h2>OVERVIEW</h2>
<p><b>gdalwarp</b> transforms images between different coordinate reference systems and spatial resolutions.</p>
<p>First, <b>gdalwarp</b> must determine the extent and resolution of the output, if these have not been specified using <i>-te</i> and <i>-tr</i>. These are determined by transforming a sample of points from the source CRS to the destination CRS. Details of the procedure can be found in the documentation for <i>GDALSuggestedWarpOutput()</i>. If multiple inputs are provided to <b>gdalwarp</b>, the output extent will be calculated to cover all of them, at a resolution consistent with the highest-resolution input.</p>
<p>Once the dimensions of the output image have been determined, <b>gdalwarp</b> divides the output image into chunks that can be processed independently within the amount of memory specified by <i>-wm</i>. <b>gdalwarp</b> then iterates over scanlines in these chunks, and for each output pixel determines a rectangular region of source pixels that contribute to the value of the output pixel. The dimensions of this rectangular region are typically determined by estimating the relative scales of the source and destination raster, but can be manually specified (see documentation of the <b>XSCALE</b> parameter in <i>GDALWarpOptions::papszWarpOptions</i>). Because the source region is a simple rectangle, it is not possible for an output pixel to be associated with source pixels from both sides of the antimeridian or pole (when transforming from geographic coordinates).</p>
<p>The rectangular region of source pixels is then provided to a function that performs the resampling algorithm selected with <i>-r</i>. Depending on the resampling algorithm and relative scales of the source and destination rasters, source pixels may be weighted either according to the approximate fraction of the source pixel that is covered by the destination pixel (e.g., &quot;mean&quot; and &quot;sum&quot; resampling), or by horizontal and vertical Cartesian distances between the center of the source pixel and the center of the target pixel (e.g., bilinear or cubic spline resampling). In the latter case, the relative weight of an individual source pixel is determined by the product of the weights determined for its row and column; the diagonal Cartesian distance is not calculated.</p> <h2>MULTIPLE INPUT FILES</h2>
<p>When multiple inputs are provided to <b>gdalwarp</b>, they are processed independently in the order they are listed. This may introduce edge effects near the boundaries of the input files, because output pixel values will be derived from the final input only. To avoid this, non-overlapping input files may first be combined into a <i>VRT file</i> (e.g., using <i>gdalbuildvrt</i>). This will allow <b>gdalwarp</b> to use pixels from all inputs when calculating output pixel values.</p> <h2>WRITING TO AN EXISTING FILE</h2>
<p>Mosaicing into an existing output file is supported if the output file already exists. The spatial extent of the existing file will not be modified to accommodate new data, so you may have to remove it in that case, or use the <i>-overwrite</i> option.</p>
<p>Polygon cutlines may be used as a mask to restrict the area of the destination file that may be updated, including blending. If the OGR layer containing the cutline features has no explicit SRS, the cutline features are assumed to be in the SRS of the destination file. When writing to a not yet existing target dataset, its extent will be the one of the original raster unless <i>-te</i> or <i>-crop_to_cutline</i> are specified.</p> <h2>NODATA / SOURCE VALIDITY MASK HANDLING</h2>
<p>Invalid values in source pixels, either identified through a nodata value metadata set on the source band, a mask band, an alpha band or the use of <i>-srcnodata</i> will not be used in interpolation. The details of how it is taken into account depends on the resampling kernel:</p> <ul> <li>for nearest resampling, for each target pixel, the coordinate of its center is projected back to source coordinates and the source pixel containing that coordinate is identified. If this source pixel is invalid, the target pixel is considered as nodata.</li> <li>for bilinear, cubic, cubicspline and lanczos, for each target pixel, the coordinate of its center is projected back to source coordinates and a corresponding source pixel is identified. If this source pixel is invalid, the target pixel is considered as nodata (in this case, valid pixels within the kernel radius would not be considered). Given that those resampling kernels have a non-null kernel radius, this source pixel is just one among other several source pixels, and it might be possible that there are invalid values in those other contributing source pixels. The weights used to take into account those invalid values will be set to zero to ignore them.</li> <li>for the other resampling methods, source pixels contributing to the target pixel are ignored if invalid. Only the valid ones are taken into account. If there are none, the target pixel is considered as nodata.</li>
</ul><p>If using <i>-srcnodata</i> for multiple images with different invalid values, you need to either (a) pre-process them to have the same to-be-ignored value, or (b) set the nodata flag for each file. Use (b) if you need to preserve the original values for some reason, for example:</p> 
<pre># for this image we want to ignore black (0)
gdalwarp -srcnodata 0 -dstnodata 0 orig-ignore-black.tif black-nodata.tif
# and now we want to ignore white (0)
gdalwarp -srcnodata 255 -dstnodata 255 orig-ignore-white.tif white-nodata.tif
# and finally ignore a particular blue-grey (RGB 125 125 150)
gdalwarp -srcnodata &quot;125 125 150&quot; -dstnodata &quot;125 125 150&quot; orig-ignore-grey.tif grey-nodata.tif
# now we can mosaic them all and not worry about nodata parameters
gdalwarp black-nodata.tif grey-nodata.tif white-nodata.tif final-mosaic.tif
</pre>
<h2>APPROXIMATE TRANSFORMATION</h2>
<p>By default <b>gdalwarp</b> uses a linear approximator for the transformations with a permitted error of 0.125 pixels in the source dataset. For each processing chunk, the approximator precisely transforms three points per output scanline (the start, middle, and end) from a row and column in the output dataset to a row and column in the source dataset. It then compares a linear approximation of the center point coordinates to the precisely transformed value. If the sum of the horizontal and vertical errors is less than the error threshold then the remaining source points are approximated using linear interpolation between the start and middle point, and between the middle and end point. If the error exceeds the threshold, the scanline is split into two sections and the approximator is recursively applied to each section until the error is less than the threshold or all points have been exactly computed.</p>
<p>Note that a processing chunk does not necessarily correspond to a whole destination scanline. If the output dataset is tiled, its shape will typically be one or several tiles. The <b>OPTIMIZE_SIZE</b> warping option and the value of the <i>-wm</i> option can also influence the shape of the processing chunk. Consequently, for a single (non-zero) value of the error threshold, the linear approximation might result in slightly different values in coordinate transformation, but all of them within the permitted error.</p>
<p>The error threshold (in source dataset pixels) can be controlled with the gdalwarp <i>-et</i> switch. If you want to compare a true pixel-by-pixel reprojection use <i>-et 0</i> which disables this approximator entirely.</p> <h2>VERTICAL TRANSFORMATION</h2>
<p>While gdalwarp is most commonly used to perform coordinate transformations in the 2D space, it can also perform vertical transformations. Vertical transformations are automatically performed when the following two conditions are met:</p> <ul> <li>at least one of the source or target CRS has an explicit vertical CRS (as part of a compound CRS) or is a 3D (generally geographic) CRS, and</li> <li>the raster has a single band</li>
</ul><p>This mode can also be forced by using the <i>-vshift</i> (this is essentially useful when the CRS involved are not explicitly 3D, but a transformation pipeline is specified with <i>-ct</i>), or disabled with <i>-novshift</i>.</p>
<p>When a vertical transformation is involved, typically a shift value read in a geoid grid will be applied. This may require such grid(s) to be installed, or PROJ networking capabilities to be enabled. Consult <i>PROJ</i> documentation for more details. In addition to a shift, the raster values may be multiplied by a factor to take into account vertical unit changes. In priority, the value returned by <i>GDALRasterBand::GetUnitType()</i> is used. The following values are currently recognized: <b>m</b>, <b>metre</b>, <b>metre</b>, <b>ft</b>, <b>foot</b>, <b>US survey foot</b>. If there is no defined unit type at the band level, the vertical unit of the source CRS is used. The vertical unit of the target CRS is also used to determine that conversion factor. The conversion factor may be overridden by setting the <b>MULT_FACTOR_VERTICAL_SHIFT</b> warping option with <i>-wo</i>. For example <b>-wo MULT_FACTOR_VERTICAL_SHIFT=1</b> to disable any vertical unit change.</p> <h2>MEMORY USAGE</h2>
<p>Adding RAM will almost certainly increase the speed of <b>gdalwarp</b>. That's not at all the same as saying that it is worth it, or that the speed increase will be significant. Disks are the slowest part of the process. By default <b>gdalwarp</b> won't take much advantage of RAM. Using the flag <i>-wm 500</i> will operate on 500MB chunks at a time which is better than the default. The warp memory specified by <i>-wm</i> is shared among all threads, so it is especially beneficial to increase this value when running <b>gdalwarp</b> with <i>-wo NUM_THREADS</i> (or its equivalent <i>GDAL_NUM_THREADS</i>) greater than 1.</p>
<p>Increasing the I/O block cache size may also help. This can be done by setting the <i>GDAL_CACHEMAX</i> configuration like:</p> 
<pre>gdalwarp --config GDAL_CACHEMAX 500 -wm 500 ...
</pre>
<p>This uses 500MB of RAM for read/write caching, and 500MB of RAM for working buffers during the warp. Beyond that it is doubtful more memory will make a substantial difference.</p>
<p>Check CPU usage while <b>gdalwarp</b> is running. If it is substantially less than 100% then you know things are IO bound. Otherwise they are CPU bound. The <b>--debug</b> option may also provide useful information. For instance, after running the following:</p> 
<pre>gdalwarp --debug on abc.tif def.tif
</pre>
<p>a message like the following will be output:</p> 
<pre>GDAL: 224 block reads on 32 block band 1 of utm.tif
</pre>
<p>In this case it is saying that band 1 of <b>utm.tif</b> has 32 blocks, but that 224 block reads were done, implying that lots of data was having to be re-read, presumably because of a limited IO cache. You will also see messages like:</p> 
<pre>GDAL: GDALWarpKernel()::GWKNearestNoMasksByte()
Src=0,0,512x512 Dst=0,0,512x512
</pre>
<p>The Src/Dst windows show you the &quot;chunk size&quot; being used. In this case my whole image which is very small. If you find things are being broken into a lot of chunks increasing <i>-wm</i> may help somewhat.</p>
<p>But far more important than memory are ensuring you are going through an optimized path in the warper. If you ever see it reporting <b>GDALWarpKernel()::GWKGeneralCase()</b> you know things will be relatively slow. Basically, the fastest situations are nearest neighbour resampling on 8bit data without nodata or alpha masking in effect.</p> <h2>COMPRESSED OUTPUT</h2>
<p>In some cases, the output of <b>gdalwarp</b> may be much larger than the original, even if the same compression algorithm is used. By default, <b>gdalwarp</b> operates on chunks that are not necessarily aligned with the boundaries of the blocks/tiles/strips of the output format, so this might cause repeated compression/decompression of partial blocks, leading to lost space in the output format.</p>
<p>The situation can be improved by using the <b>OPTIMIZE_SIZE</b> warping option (<i>-wo OPTIMIZE_SIZE=YES</i>), but note that depending on the source and target projections, it might also significantly slow down the warping process.</p>
<p>Another possibility is to use <b>gdalwarp</b> without compression and then follow up with <b>gdal_translate</b> with compression:</p> 
<pre>gdalwarp infile tempfile.tif ...options...
gdal_translate tempfile.tif outfile.tif -co compress=lzw ...etc.
</pre>
<p>Alternatively, you can use a VRT file as the output format of <b>gdalwarp</b>. The VRT file is just an XML file that will be created immediately. The <b>gdal_translate</b> operations will be of course a bit slower as it will do the real warping operation.</p> 
<pre>gdalwarp -of VRT infile tempfile.vrt ...options...
gdal_translate tempfile.vrt outfile.tif -co compress=lzw ...etc.
</pre>
<h2>FREQUENTLY ASKED QUESTIONS</h2>
<p>Q1. Why does the quality of the output looks so bad (no anti-aliasing)?</p>
<p>Did you specify a resampling method, with <i>-r</i>, other than the default nearest neighbour?</p>
<p>Q2. Why do I get slightly different results whether the output dataset is tiled or not?</p>
<p>This is related to the fact that an approximate coordinate transformation is used by default to speed-up computation. If you want to get the same results whether the output is tiled or not, set <i>-et</i> to zero. Note, however, that this will only work for relatively small images; other factors can still result in different result. See following question (Q3).</p>
<p>Q3. Why do I observe artifacts, that look like resolution changes and are aligned with rectangular areas of the output raster, when warping sufficiently large rasters, particularly in areas where the reprojection involves significant deformation and only with non-nearest resampling ?</p>
<p>The warping engine operates on rectangular areas of the output dataset (generally aligned with tile boundaries for a compressed tile dataset).</p>
<p>During reprojection, a single source pixel does not generally correspond to a single output pixel. The resampling method must therefore properly account for this and compute a ratio between the number of source and target pixels in the horizontal (X) and vertical (Y) directions. These ratios are computed per warping chunk. This maximizes the local quality of the warping but has the downside of creating visual discontinuities between warping chunks.</p>
<p>If you favor a seamless result, you may manually specify the XSCALE and YSCALE warping options with <i>-wo</i>. The XSCALE (resp. YSCALE) value is the ratio expressing the resampling factor, i.e. the number of destination pixels per source pixel, along the horizontal (resp. vertical) axis. It equals to one for no resampling, is below one for downsampling, and above one for upsampling.</p> <h2>EXAMPLES</h2> <dl> 
<dt>•</dt> 
<dd>Basic transformation:</dd>
</dl>
<pre>gdalwarp -t_srs EPSG:4326 input.tif output.tif
</pre>
<dl> 
<dt>•</dt> 
<dd>For instance, an eight bit spot scene stored in GeoTIFF with control points mapping the corners to lat/long could be warped to a UTM projection with a command like this:</dd>
</dl>
<pre>gdalwarp -t_srs '+proj=utm +zone=11 +datum=WGS84' -overwrite raw_spot.tif utm11.tif
</pre>
<dl> 
<dt>•</dt> 
<dd>For instance, the second channel of an ASTER image stored in HDF with control points mapping the corners to lat/long could be warped to a UTM projection with a command like this:</dd>
</dl>
<pre>gdalwarp -overwrite HDF4_SDS:ASTER_L1B:&quot;pg-PR1B0000-2002031402_100_001&quot;:2 \
    pg-PR1B0000-2002031402_100_001_2.tif
</pre>
<dl> 
<dt>•</dt> 
<dd>To apply a cutline on a un-georeferenced image and clip from pixel (220,60) to pixel (1160,690):</dd>
</dl>
<pre>gdalwarp -overwrite -to SRC_METHOD=NO_GEOTRANSFORM -to DST_METHOD=NO_GEOTRANSFORM \
    -te 220 60 1160 690 -cutline cutline.csv in.png out.tif
</pre>
<p>where cutline.csv content is like:</p> 
<pre>id,WKT
1,&quot;POLYGON((....))&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd>To transform a DEM from geoid elevations (using EGM96) to WGS84 ellipsoidal heights:</dd>
</dl>
<pre>gdalwarp -overwrite in_dem.tif out_dem.tif -s_srs EPSG:4326+5773 -t_srs EPSG:4979
</pre>
<h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALWarp()</i>.</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
