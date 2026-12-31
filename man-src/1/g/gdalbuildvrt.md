---

title: "gdalbuildvrt(1)"
name: "gdalbuildvrt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalbuildvrt/"
description: "gdalbuildvrt – Builds a VRT from a list of datasets."
---

<p>gdalbuildvrt – Builds a VRT from a list of datasets.</p> <h2>SYNOPSIS</h2>
<pre><code>gdalbuildvrt [--help] [--long-usage] [--help-general]
             [--quiet]
             [[-strict]|[-non_strict]]
             [-tile_index &lt;field_name&gt;]
             [-resolution user|average|common|highest|lowest|same]
             [-tr &lt;xres&gt; &lt;yres&gt;] [-input_file_list &lt;filename&gt;]
             [[-separate]|[-pixel-function &lt;function&gt;]]
             [-pixel-function-arg &lt;NAME&gt;=&lt;VALUE&gt;]...
             [-allow_projection_difference] [-sd &lt;n&gt;] [-tap]
             [-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;] [-addalpha] [-b &lt;band&gt;]...
             [-hidenodata] [-overwrite]
             [-srcnodata "&lt;value&gt;[ &lt;value&gt;]..."]
             [-vrtnodata "&lt;value&gt;[ &lt;value&gt;]..."] [-a_srs &lt;srs_def&gt;]
             [-r nearest|bilinear|cubic|cubicspline|lanczos|average|mode]
             [-oo &lt;NAME&gt;=&lt;VALUE&gt;]... [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
             [-ignore_srcmaskband]
             [-nodata_max_mask_threshold &lt;threshold&gt;]
             &lt;vrt_dataset_name&gt; [&lt;src_dataset_name&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>This program builds a raster <i>VRT (Virtual Dataset)</i> that is a mosaic of a list of input GDAL datasets. The list of input GDAL datasets can be specified at the end of the command line, put in a text file (one filename per line) for very long lists, or it can be a MapServer tileindex (see the <i>gdaltindex</i> utility). If using a tile index, all entries in the tile index will be added to the VRT.</p>
<p><b>NOTE:</b></p> <p>Starting with GDAL 3.9, for virtual mosaics with a very large number of source rasters (hundreds of thousands of source rasters, or more), it is advised to use the <i>gdaltindex</i> utility to generate a tile index compatible with the <i>GTI</i> driver.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster mosaic</i> and <i>gdal raster stack</i>.</p>
<p>With <i>-separate</i>, each input goes into a separate band in the VRT dataset. Otherwise, the files are considered as source rasters of a larger mosaic and the VRT file has the same number of bands as the input files.</p>
<p>If one GDAL dataset is made of several subdatasets and has 0 raster bands, all the subdatasets will be added to the VRT rather than the dataset itself.</p>
<p><b>gdalbuildvrt</b> does some checks to ensure that all files that will be put in the resulting VRT have similar characteristics: number of bands, projection, color interpretation, etc. If not, files that do not match the common characteristics will be skipped unless <i>-strict</i> is used. (This is only true in the default mode, and not when using the <i>-separate</i> option)</p>
<p>Starting with GDAL 3.12, a function (e.g., <b>min</b>, <b>mean</b>, <b>median</b>) can be specified (<i>-pixel-function</i>) to calculate pixel values from overlapping inputs. If no function is specified, or in earlier versions, the order of the input list is used to determine priority. Files that are listed at the end are the ones from which the content will be fetched. Note that nodata will be taken into account to potentially fetch data from lower-priority datasets, but currently, alpha channel is not taken into account to do alpha compositing (so a source with alpha=0 appearing on top of another source will override its content). This might be changed in later versions.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-tileindex &lt;field_name&gt;</b></dt> 
<dd>Use the specified value as the tile index field, instead of the default value which is 'location'.</dd>
</dl><dl> 
<dt><b>-resolution {highest|lowest|average|user|same}</b></dt> 
<dd>In case the resolution of all input files is not the same, the <i>-resolution</i> flag enables the user to control the way the output resolution is computed. <p><i>highest</i> will pick the smallest values of pixel dimensions within the set of source rasters.</p> <p><i>lowest</i> will pick the largest values of pixel dimensions within the set of source rasters.</p> <p><i>average</i> is the default and will compute an average of pixel dimensions within the set of source rasters.</p> <p><i>user</i> must be used in combination with the <i>-tr</i> option to specify the target resolution.</p> <p><i>same</i> (added in GDAL 3.11) checks that all source rasters have the same resolution and errors out when this is not the case.</p> <p><i>common</i> (added in GDAL 3.11) determines the greatest common divisor of the source pixel dimensions, e.g. 0.2 for source pixel dimensions of 0.4 and 0.6.</p> </dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt;</b></dt> 
<dd>Set target resolution. The values must be expressed in georeferenced units. Both must be positive values. Specifying these values is of course incompatible with highest|lowest|average values for <i>-resolution</i> option.</dd>
</dl><dl> 
<dt><b>-tap</b></dt> 
<dd>(target aligned pixels) align the coordinates of the extent of the output file to the values of the <i>-tr</i>, such that the aligned extent includes the minimum extent. Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values.</dd>
</dl><dl> 
<dt><b>-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>Set georeferenced extents of VRT file. The values must be expressed in georeferenced units. If not specified, the extent of the VRT is the minimum bounding box of the set of source rasters. Pixels within the extent of the VRT but not covered by a source raster will be read as valid pixels with a value of zero unless a NODATA value is specified using <i>-vrtnodata</i> or an alpha mask band is added with <i>-addalpha</i>.</dd>
</dl><dl> 
<dt><b>-addalpha</b></dt> 
<dd>Adds an alpha mask band to the VRT when the source raster have none. Mainly useful for RGB sources (or grey-level sources). The alpha band is filled on-the-fly with the value 0 in areas without any source raster, and with value 255 in areas with source raster. The effect is that a RGBA viewer will render the areas without source rasters as transparent and areas with source rasters as opaque. This option is not compatible with <i>-separate</i>.</dd>
</dl><dl> 
<dt><b>-hidenodata</b></dt> 
<dd>Even if any band contains nodata value, giving this option makes the VRT band not report the NoData. Useful when you want to control the background color of the dataset. By using along with the -addalpha option, you can prepare a dataset which doesn't report nodata value but is transparent in areas with no data.</dd>
</dl><dl> 
<dt><b>-srcnodata &quot;&lt;value&gt;[ &lt;value&gt;]...&quot;</b></dt> 
<dd>Set nodata values for input bands (different values can be supplied for each band). If more than one value is supplied all values should be quoted to keep them together as a single operating system argument. If the option is not specified, the intrinsic nodata settings on the source datasets will be used (if they exist). The value set by this option is written in the NODATA element of each <b>ComplexSource</b> element. Use a value of <b>None</b> to ignore intrinsic nodata settings on the source datasets.</dd>
</dl><dl> 
<dt><b>-ignore_srcmaskband</b></dt> 
<dd>Added in version 3.3.  <p>Starting with GDAL 3.3, if a source has a mask band (internal/external mask band, or alpha band), a <b>&lt;ComplexSource&gt;</b> element is created by default with a <b>&lt;UseMaskBand&gt;true&lt;/UseMaskBand&gt;</b> child element, to instruct the VRT driver to use the mask band of the source to mask pixels being composited. This is a generalization of the NODATA element. When specifying the <i>-ignore_srcmaskband</i> option, the mask band of sources will not be taken into account, and in case of overlapping between sources, the last one will override previous ones in areas of overlap.</p> </dd>
</dl><dl> 
<dt><b>-nodata_max_mask_threshold &lt;threshold&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Insert a <b>&lt;NoDataFromMaskSource&gt;</b> source, which replaces the value of the source with the value of <i>-vrtnodata</i> (or 0 if not specified) when the value of the mask band of the source is less or equal to the threshold. This is typically used to transform a R,G,B,A image into a R,G,B one with a NoData value.</p> </dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Select an input &lt;band&gt; to be processed. Bands are numbered from 1. If input bands not set all bands will be added to the VRT. Multiple <i>-b</i> switches may be used to select a set of input bands.</dd>
</dl><dl> 
<dt><b>-sd &lt;n&gt;</b></dt> 
<dd>If the input dataset contains several subdatasets, use a subdataset with the specified number (starting from 1). This is an alternative to giving the full subdataset name as an input to the utility.</dd>
</dl><dl> 
<dt><b>-vrtnodata &quot;&lt;value&gt;[ &lt;value&gt;]...&quot;</b></dt> 
<dd>Set nodata values at the VRT band level (different values can be supplied for each band). If more than one value is supplied, all values should be quoted to keep them together as a single operating system argument (<i>Example 4</i>). If the option is not specified, intrinsic nodata settings on the first dataset will be used (if they exist). The value set by this option is written in the <b>NoDataValue</b> element of each <b>VRTRasterBand element</b>. Use a value of <i>None</i> to ignore intrinsic nodata settings on the source datasets.</dd>
</dl><dl> 
<dt><b>-separate</b></dt> 
<dd>Place each input file into a separate band. See <i>Example 3</i>. Contrary to the default mode, it is not required that all bands have the same datatype. This option is mutually exclusive with <i>-pixel-function</i>. <p>Starting with GDAL 3.8, all bands of each input file are added as separate VRT bands, unless <i>-b</i> is specified to select a subset of them. Before GDAL 3.8, only the first band of each input file was placed into a new VRT band, and <i>-b</i> was ignored.</p> </dd>
</dl><dl> 
<dt><b>-pixel-function</b></dt> 
<dd>Specify a function name to calculate a value from overlapping inputs. For a list of available pixel functions, see <i>Built-in Pixel Functions</i>. If no function is specified, values will be taken from the last overlapping input. This option is mutually exclusive with with <i>-separate</i>. <p>Added in version 3.12.</p>  </dd>
</dl><dl> 
<dt><b>-pixel-function-arg</b></dt> 
<dd>Specify an argument to be provided to a pixel function, in the format <b>&lt;NAME&gt;=&lt;VALUE&gt;</b>. Multiple arguments may be specified by repeating this option. <p>Added in version 3.12.</p>  </dd>
</dl><dl> 
<dt><b>-allow_projection_difference</b></dt> 
<dd>When this option is specified, the utility will create a VRT even if the input datasets do not have the same projection. Note: this does not mean that they will be reprojected. Their projection will just be ignored.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Override the projection for the output file. The &lt;srs_def&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. No reprojection is done.</dd>
</dl><dl> 
<dt><b>-r {nearest|bilinear|cubic|cubicspline|lanczos|average|mode}</b></dt> 
<dd>Select a resampling algorithm. Nearest is the default</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format-specific)</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Specify a <i>VRT driver creation option</i>. <p>Added in version 3.10.</p>  </dd>
</dl><dl> 
<dt><b>-input_file_list &lt;filename&gt;</b></dt> 
<dd>Specify a text file with an input filename on each line. See <i>Example 2</i>.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>Disable the progress bar on the console</dd>
</dl><dl> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite the VRT if it already exists.</dd>
</dl><dl> 
<dt><b>-strict</b></dt> 
<dd>Turn warnings as failures. This is mutually exclusive with <i>-non_strict</i>, the latter which is the default. <p>Added in version 3.4.2.</p>  </dd>
</dl><dl> 
<dt><b>-non_strict</b></dt> 
<dd>Skip source datasets that have issues with warnings, and continue processing. This is the default. <p>Added in version 3.4.2.</p>  </dd>
</dl><dl> 
<dt><b>-write_absolute_path</b></dt> 
<dd>Added in version 3.12.0.  <p>Enables writing the absolute path of the input datasets. By default, input filenames are written in a relative way with respect to the VRT filename (when possible).</p> </dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1: Make a virtual mosaic from all TIFF files contained in a directory</h3> 
<pre>gdalbuildvrt doq_index.vrt doq/*.tif
</pre>
<h3>Example 2: Make a virtual mosaic from files whose name is specified in a text file</h3> 
<pre>gdalbuildvrt -input_file_list my_list.txt doq_index.vrt
</pre>
<h3>Example 3: Make a RGB virtual mosaic from 3 single-band input files</h3> 
<pre>gdalbuildvrt -separate rgb.vrt red.tif green.tif blue.tif
</pre>
<h3>Example 4: Make a virtual mosaic with blue background colour (RGB: 0 0 255)</h3> 
<pre>gdalbuildvrt -hidenodata -vrtnodata &quot;0 0 255&quot; doq_index.vrt doq/*.tif
</pre>
<h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALBuildVRT()</i>.</p> <h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
