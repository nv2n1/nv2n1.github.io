---

title: "gdal_polygonize(1)"
name: "gdal_polygonize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_polygonize/"
description: "gdal_polygonize – Produces a polygon feature layer from a raster."
---

<p>gdal_polygonize – Produces a polygon feature layer from a raster.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_polygonize [--help] [--help-general]
                   [-8] [-o &lt;name&gt;=&lt;value&gt;]... [-nomask]
                   [-mask &lt;filename&gt;] &lt;raster_file&gt; [-b &lt;band&gt;]
                   [-q] [-f &lt;ogr_format&gt;] [-lco &lt;name&gt;=&lt;value&gt;]...
                   [-overwrite] &lt;out_file&gt; [&lt;layer&gt;] [&lt;fieldname&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This utility creates vector polygons for all connected regions of pixels in the raster sharing a common pixel value. Each polygon is created with an attribute indicating the pixel value of that polygon. A raster mask may also be provided to determine which pixels are eligible for processing.</p>
<p>The utility will create the output vector datasource if it does not already exist, otherwise it will try to append to an existing one.</p>
<p>The utility is based on the :<i>GDALPolygonize()</i> function which has additional details on the algorithm.</p>
<p><b>NOTE:</b></p> <p>gdal_polygonize is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster polygonize</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-8</b></dt> 
<dd>Use 8 connectedness. Default is 4 connectedness.</dd>
</dl><dl> 
<dt><b>-nomask</b></dt> 
<dd>Do not use the default validity mask for the input band (such as nodata, or alpha masks).</dd>
</dl><dl> 
<dt><b>-mask &lt;filename&gt;</b></dt> 
<dd>Use the first band of the specified file as a validity mask (zero is invalid, non-zero is valid). If not specified, the default validity mask for the input band (such as nodata, or alpha masks) will be used (unless -nomask is specified)</dd>
</dl><dl> 
<dt><b>&lt;raster_file&gt;</b></dt> 
<dd>The source raster file from which polygons are derived.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>The band on &lt;raster_file&gt; to build the polygons from. The value can also be set to &quot;mask&quot;, to indicate that the mask band of the first band must be used (or &quot;mask,band_number&quot; for the mask of a specified band)</dd>
</dl><dl> 
<dt><b>-f &lt;ogr_format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name</dd>
</dl><dl> 
<dt><b>-o &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.7.  <p>Polygonize option. See :<i>GDALPolygonize()</i> documentation.</p> </dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.7.  <p>Layer creation option (format specific)</p> </dd>
</dl><dl> 
<dt><b>-overwrite</b></dt> 
<dd>Added in version 3.8.  <p>Overwrite the output layer if it already exists.</p> </dd>
</dl><dl> 
<dt><b>&lt;out_file&gt;</b></dt> 
<dd>The destination vector file to which the polygons will be written.</dd>
</dl><dl> 
<dt><b>&lt;layer&gt;</b></dt> 
<dd>The name of the layer created to hold the polygon features.</dd>
</dl><dl> 
<dt><b>&lt;fieldname&gt;</b></dt> 
<dd>The name of the field to create (defaults to &quot;DN&quot;).</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>The script runs in quiet mode. The progress monitor is suppressed and routine messages are not displayed.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
