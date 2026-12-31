---

title: "gdal_proximity(1)"
name: "gdal_proximity"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_proximity/"
description: "gdal_proximity – Produces a raster proximity map."
---

<p>gdal_proximity – Produces a raster proximity map.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_proximity [--help] [--help-general]
                  &lt;srcfile&gt; &lt;dstfile&gt; [-srcband &lt;n&gt;] [-dstband &lt;n&gt;]
                  [-of &lt;format&gt;] [-co &lt;name&gt;=&lt;value&gt;]...
                  [-ot Byte/UInt16/UInt32/Float32/etc]
                  [-values &lt;n&gt;,&lt;n&gt;,&lt;n&gt;] [-distunits {PIXEL|GEO}]
                  [-maxdist &lt;n&gt;] [-nodata &lt;n&gt;] [-use_input_nodata {YES|NO}]
                  [-fixed-buf-val &lt;n&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal_proximity</b> generates a raster proximity map indicating the distance from the center of each pixel to the center of the nearest pixel identified as a target pixel. Target pixels are those in the source raster for which the raster pixel value is in the set of target pixel values.</p>
<p><b>NOTE:</b></p> <p>gdal_proximity is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster proximity</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>&lt;srcfile&gt;</b></dt> 
<dd>The source raster file used to identify target pixels.</dd>
</dl><dl> 
<dt><b>&lt;dstfile&gt;</b></dt> 
<dd>The destination raster file to which the proximity map will be written. It may be a pre-existing file of the same size as srcfile. If it does not exist it will be created.</dd>
</dl><dl> 
<dt><b>-srcband &lt;n&gt;</b></dt> 
<dd>Identifies the band in the source file to use (default is 1).</dd>
</dl><dl> 
<dt><b>-dstband &lt;n&gt;</b></dt> 
<dd>Identifies the band in the destination file to use (default is 1).</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Specify a data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>Float32</b> (default), or <b>Float64</b>.</dd>
</dl><dl> 
<dt><b>-values &lt;n&gt;,&lt;n&gt;,&lt;n&gt;</b></dt> 
<dd>A list of target pixel values in the source image to be considered target pixels. If not specified, all non-zero pixels will be considered target pixels.</dd>
</dl><dl> 
<dt><b>-distunits {PIXEL|GEO}</b></dt> 
<dd>Indicate whether distances generated should be in pixel or georeferenced coordinates (default PIXEL).</dd>
</dl><dl> 
<dt><b>-maxdist &lt;n&gt;</b></dt> 
<dd>The maximum distance to be generated. The nodata value will be used for pixels beyond this distance. If a nodata value is not provided, the output band will be queried for its nodata value. If the output band does not have a nodata value, then the value 65535 will be used. Distance is interpreted in pixels unless -distunits GEO is specified.</dd>
</dl><dl> 
<dt><b>-nodata &lt;n&gt;</b></dt> 
<dd>Specify a nodata value to use for the destination proximity raster.</dd>
</dl><dl> 
<dt><b>-use_input_nodata {YES|NO}</b></dt> 
<dd>Indicate whether nodata pixels in the input raster should be nodata in the output raster (default NO).</dd>
</dl><dl> 
<dt><b>-fixed-buf-val &lt;n&gt;</b></dt> 
<dd>Specify a value to be applied to all pixels that are within the -maxdist of target pixels (including the target pixels) instead of a distance value.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
