---

title: "gdal_fillnodata(1)"
name: "gdal_fillnodata"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_fillnodata/"
description: "gdal_fillnodata – Fill raster regions by interpolation from edges."
---

<p>gdal_fillnodata – Fill raster regions by interpolation from edges.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_fillnodata [--help] [--help-general] [-q] [-md &lt;max_distance&gt;]
           [-si &lt;smoothing_iterations&gt;] [-o &lt;name&gt;=&lt;value&gt; [&lt;name&gt;=&lt;value&gt; ...]]
           [-mask &lt;filename&gt;] [-interp {inv_dist,nearest}] [-b &lt;band&gt;]
           [-of &lt;gdal_format&gt;] [-co &lt;name&gt;=&lt;value&gt;]
           &lt;src_file&gt; &lt;dst_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal_fillnodata</b> fills selection regions (usually nodata areas) by interpolating from valid pixels around the edges of the area.</p>
<p>Additional details on the algorithm are available in the <i>GDALFillNodata()</i> docs.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster fill-nodata</i>.</p>
<p><b>NOTE:</b></p> <p>gdal_fillnodata is a Python utility, and is only available if GDAL Python bindings are available.</p><dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>The script runs in quiet mode. The progress monitor is suppressed and routine messages are not displayed.</dd>
</dl><dl> 
<dt><b>-md &lt;max_distance&gt;</b></dt> 
<dd>The maximum distance (in pixels) that the algorithm will search out for values to interpolate. The default is 100 pixels.</dd>
</dl><dl> 
<dt><b>-si &lt;smooth_iterations&gt;</b></dt> 
<dd>The number of 3x3 average filter smoothing iterations to run after the interpolation to dampen artifacts. The default is zero smoothing iterations.</dd>
</dl><dl> 
<dt><b>-o &lt;name&gt;=&lt;value&gt;</b></dt> 
<dd>Specify a special argument to the algorithm. Currently none are supported.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>The band to operate on, by default the first band is operated on.</dd>
</dl><dl> 
<dt><b>-mask &lt;filename&gt;</b></dt> 
<dd>Use the first band of the specified file as a validity mask (zero is invalid, non-zero is valid).</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. The default is <i>GTiff -- GeoTIFF File Format</i>. Use the short format name.</dd>
</dl><dl> 
<dt><b>-interp {inv_dist,nearest}</b></dt> 
<dd>Added in version 3.9.  <p>By default, pixels are interpolated using an inverse distance weighting (<b>inv_dist</b>). It is also possible to choose a nearest neighbour (<b>nearest</b>) strategy.</p> </dd>
</dl><dl> 
<dt><b>&lt;srcfile&gt;</b></dt> 
<dd>The source raster file used to identify target pixels. Only one band is used.</dd>
</dl><dl> 
<dt><b>&lt;dstfile&gt;</b></dt> 
<dd>The new file to create with the interpolated result.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
