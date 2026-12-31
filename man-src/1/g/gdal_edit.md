---

title: "gdal_edit(1)"
name: "gdal_edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_edit/"
description: "gdal_edit – Edit in place various information of an existing GDAL dataset."
---

<p>gdal_edit – Edit in place various information of an existing GDAL dataset.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_edit [--help] [--help-general] [-ro] [-a_srs &lt;srs_def&gt;]
        [-a_ullr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;] [-a_ulurll &lt;ulx&gt; &lt;uly&gt; &lt;urx&gt; &lt;ury&gt; &lt;llx&gt; &lt;lly&gt;]
        [-tr &lt;xres&gt; &lt;yres&gt;] [-unsetgt] [-unsetrpc] [-a_nodata &lt;value&gt;] [-unsetnodata]
        [-a_coord_epoch &lt;epoch&gt;] [-unsetepoch]
        [-unsetstats] [-stats] [-approx_stats]
        [-setstats &lt;min&gt; &lt;max&gt; &lt;mean&gt; &lt;stddev&gt;]
        [-scale &lt;value&gt;] [-offset &lt;value&gt;] [-units &lt;value&gt;]
        [-colorinterp_&lt;X&gt; {red|green|blue|alpha|gray|undefined|pan|coastal|rededge|nir|swir|mwir|lwir|...}]...
        [-gcp &lt;pixel&gt; &lt;line&gt; &lt;easting&gt; &lt;northing&gt; [&lt;elevation&gt;]]...
        [-unsetmd] [-oo &lt;NAME&gt;=&lt;VALUE&gt;]... [-mo &lt;META-TAG&gt;=&lt;VALUE&gt;]...
        &lt;datasetname&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal_edit</b> can be used to edit in place various information of an existing GDAL dataset (projection, geotransform, nodata, metadata).</p>
<p>It works only with raster formats that support update access to existing datasets.</p>
<p><b>CAUTION:</b></p> <p>Depending on the format, older values of the updated information might still be found in the file in a &quot;ghost&quot; state, even if no longer accessible through the GDAL API. This is for example the case of the <i>GTiff -- GeoTIFF File Format</i> format (this is not a exhaustive list).</p><p><b>NOTE:</b></p> <p>gdal_edit is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster edit</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-ro</b></dt> 
<dd>Open the dataset in read-only. Might be useful for drivers refusing to use the dataset in update-mode. In which case, updated information will go into PAM <b>.aux.xml</b> files.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Defines the target coordinate system. This coordinate system will be written to the dataset. If the empty string or None is specified, then the existing coordinate system will be removed (for TIFF/GeoTIFF, might not be well supported besides that).</dd>
</dl><dl> 
<dt><b>-a_coord_epoch &lt;epoch&gt;</b></dt> 
<dd>Assign/override the coordinate epoch of the dataset, as a decimal year (e.g., 2021.3). <p>Added in version 3.9.</p>  </dd>
</dl><dl> 
<dt><b>-unsetepoch</b></dt> 
<dd>Remove the coordinate epoch of the dataset. <p>Added in version 3.9.</p>  </dd>
</dl><dl> 
<dt><b>-a_ullr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>Assign/override the georeferenced bounds of the dataset.</dd>
</dl><dl> 
<dt><b>-a_ulurll &lt;ulx&gt; &lt;uly&gt; &lt;urx&gt; &lt;ury&gt; &lt;llx&gt; &lt;lly&gt;</b></dt> 
<dd>Assign/override the georeferenced bounds of the dataset from three points: upper-left, upper-right and lower-left. Unlike <i>-a_ullr</i>, this also supports rotated datasets (edges not parallel to coordinate system axes). <p>Added in version 3.1.</p>  </dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt;</b></dt> 
<dd>Set target resolution. The values must be expressed in georeferenced units. Both must be positive values.</dd>
</dl><dl> 
<dt><b>-unsetgt</b></dt> 
<dd>Remove the georeference information.</dd>
</dl><dl> 
<dt><b>-unsetrpc</b></dt> 
<dd>Remove RPC information.</dd>
</dl><dl> 
<dt><b>-unsetstats</b></dt> 
<dd>Remove band statistics information.</dd>
</dl><dl> 
<dt><b>-stats</b></dt> 
<dd>Calculate and store band statistics.</dd>
</dl><dl> 
<dt><b>-setstats &lt;min&gt; &lt;max&gt; &lt;mean&gt; &lt;stddev&gt;</b></dt> 
<dd>Store user-defined values for band statistics (minimum, maximum, mean and standard deviation). If any of the values is set to None, the real statistics are calculated from the file and the ones set to None are used from the real statistics.</dd>
</dl><dl> 
<dt><b>-approx_stats</b></dt> 
<dd>Calculate and store approximate band statistics.</dd>
</dl><dl> 
<dt><b>-a_nodata &lt;value&gt;</b></dt> 
<dd>Assign a specified nodata value to output bands.</dd>
</dl><dl> 
<dt><b>-unsetnodata</b></dt> 
<dd>Remove existing nodata values.</dd>
</dl><dl> 
<dt><b>-scale &lt;value&gt;</b></dt> 
<dd>Assign a specified scale value to output bands. If a single scale value is provided it will be set for all bands. Alternatively one scale value per band can be provided, in which case the number of scale values must match the number of bands. If no scale is needed, it it recommended to set the value to 1. Scale and Offset are generally used together. For example, scale and offset might be used to store elevations in a unsigned 16bit integer file with a precision of 0.1, and starting from -100. True values would be calculated as: true_value = (pixel_value * scale) + offset <p><b>NOTE:</b></p> </dd>
</dl> <p>These values can be applied using -unscale during a <b>gdal_translate</b> run.</p><dl> 
<dt><b>-offset &lt;value&gt;</b></dt> 
<dd>Assign a specified offset value to output bands. If a single offset value is provided it will be set for all bands. Alternatively one offset value per band can be provided, in which case the number of offset values must match the number of bands. If no offset is needed, it recommended to set the value to 0. For more see scale.</dd>
</dl><dl> 
<dt><b>-units &lt;value&gt;</b></dt> 
<dd>Assign a unit to output band(s). <p>Added in version 3.1.</p>  </dd>
</dl><dl> 
<dt><b>-colorinterp_&lt;X&gt; {red|green|blue|alpha|gray|undefined|pan|coastal|rededge|nir|swir|mwir|lwir|...}</b></dt> 
<dd>Change the color interpretation of band X (where X is a valid band number, starting at 1).</dd>
</dl><dl> 
<dt><b>-gcp pixel &lt;line&gt; &lt;easting&gt; &lt;northing&gt; [&lt;elevation&gt;]</b></dt> 
<dd>Add the indicated ground control point to the dataset. This option may be provided multiple times to provide a set of GCPs.</dd>
</dl><dl> 
<dt><b>-unsetmd</b></dt> 
<dd>Remove existing metadata (in the default metadata domain). Can be combined with <i>-mo</i>.</dd>
</dl><dl> 
<dt><b>-mo &lt;META-TAG&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Passes a metadata key and value to set on the output dataset if possible. This metadata is added to the existing metadata items, unless <i>-unsetmd</i> is also specified.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Open option (format specific).</dd>
</dl><p>The <i>-a_ullr</i>, <i>-a_ulurll</i>, <i>-tr</i> and <i>-unsetgt</i> options are exclusive.</p>
<p>The <i>-unsetstats</i> and either <i>-stats</i> or <i>-approx_stats</i> options are exclusive.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLE</h2> <h3>Example 1: Override the spatial bounds of a dataset and assign metadata values</h3> 
<pre>gdal_edit -mo DATUM=WGS84 -mo PROJ=GEODETIC -a_ullr 7 47 8 46 test.ecw
</pre>
<h3>Example 2: Assign scale and offset values to dataset</h3> 
<pre>gdal_edit -scale 1e3 1e4 -offset 0 10 twoBand.tif
</pre>
<p>The values in the GeoTIFF are not changed.</p> <h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
