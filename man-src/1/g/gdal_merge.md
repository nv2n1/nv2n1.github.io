---

title: "gdal_merge(1)"
name: "gdal_merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_merge/"
description: "gdal_merge – Mosaics a set of images."
---

<p>gdal_merge – Mosaics a set of images.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_merge [--help] [--help-general]
              [-o &lt;out_filename&gt;] [-of &lt;out_format&gt;] [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
              [-ps &lt;pixelsize_x&gt; &lt;pixelsize_y&gt;] [-tap] [-separate] [-q] [-v] [-pct]
              [-ul_lr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;] [-init "&lt;value&gt;[ &lt;value&gt;]..."]
              [-n &lt;nodata_value&gt;] [-a_nodata &lt;output_nodata_value&gt;]
              [-ot &lt;datatype&gt;] [-createonly] &lt;input_file&gt; [&lt;input_file&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>This utility will automatically mosaic a set of images. All the images must be in the same coordinate system and have a matching number of bands, but they may be overlapping, and at different resolutions. In areas of overlap, the last image will be copied over earlier ones. Nodata/transparency values are considered on a band by band level, i.e. a nodata/transparent pixel on one source band will not set a nodata/transparent value on all bands for the target pixel in the resulting raster nor will it overwrite a valid pixel value.</p>
<p><b>NOTE:</b></p> <p>gdal_merge is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster mosaic</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-o &lt;out_filename&gt;</b></dt> 
<dd>The name of the output file, which will be created if it does not already exist (defaults to &quot;out.tif&quot;).</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output image bands to have a specific data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>-ps &lt;pixelsize_x&gt; &lt;pixelsize_y&gt;</b></dt> 
<dd>Pixel size to be used for the output file. If not specified the resolution of the first input file will be used.</dd>
</dl><dl> 
<dt><b>-tap</b></dt> 
<dd>(target aligned pixels) align the coordinates of the extent of the output file to the values of the -tr, such that the aligned extent includes the minimum extent. Alignment means that xmin / resx, ymin / resy, xmax / resx and ymax / resy are integer values.</dd>
</dl><dl> 
<dt><b>-ul_lr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>The extents of the output file. If not specified the aggregate extents of all input files will be used.</dd>
</dl><dl> 
<dt><b>-q, -quiet</b></dt> 
<dd>Suppress progress messages.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Generate verbose output of mosaicing operations as they are done.</dd>
</dl><dl> 
<dt><b>-separate</b></dt> 
<dd>Place each input file into a separate band.</dd>
</dl><dl> 
<dt><b>-pct</b></dt> 
<dd>Grab a pseudo-color table from the first input image, and use it for the output. Merging pseudo-colored images this way assumes that all input files use the same color table.</dd>
</dl><dl> 
<dt><b>-n &lt;nodata_value&gt;</b></dt> 
<dd>Ignore pixels from files being merged in with this pixel value.</dd>
</dl><dl> 
<dt><b>-a_nodata &lt;output_nodata_value&gt;</b></dt> 
<dd>Assign a specified nodata value to output bands.</dd>
</dl><dl> 
<dt><b>-init &lt;&quot;value(s)&quot;&gt;</b></dt> 
<dd>Pre-initialize the output image bands with these values. However, it is not marked as the nodata value in the output file. If only one value is given, the same value is used in all the bands.</dd>
</dl><dl> 
<dt><b>-createonly</b></dt> 
<dd>The output file is created (and potentially pre-initialized) but no input image data is copied into it.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Creating an image with the pixels in all bands initialized to 255</h3> 
<pre>gdal_merge -init 255 -o out.tif in1.tif in2.tif
</pre>
<h3>Example 2: Creating an RGB image that shows blue in pixels with no data</h3> 
<pre>gdal_merge -init &quot;0 0 255&quot; -o out.tif in1.tif in2.tif
</pre>
<p>The first two bands will be initialized to 0 and the third band will be initialized to 255.</p> <h3>Example 3: Passing a large list of files to gdal_merge</h3> 
<pre>ls -1 *.tif &gt; tiff_list.txt
</pre>
<p>A large list of files can be passed to <b>gdal_merge</b> by listing them in a text file using the command above on Linux, or:</p> 
<pre>dir /b /s *.tif &gt; tiff_list.txt
</pre>
<p>on Windows. The text file can then be passed to <b>gdal_merge</b> using <i>--optfile</i>:</p> 
<pre>gdal_merge -o mosaic.tif --optfile tiff_list.txt
</pre>
<h3>Example 4: Creating an RGB image by merging 3 different greyscale bands</h3>
<p>Conduct &quot;merging by stacking&quot; with the <i>-separate</i> flag. Given three greyscale files that cover the same area, you can run:</p> 
<pre>gdal_merge -separate 1.tif 2.tif 3.tif -o rgb.tif
</pre>
<p>This maps <b>1.tif</b> to red, <b>2.tif</b> to green and <b>3.tif</b> to blue.</p> <h3>Example 5: Specifying overlap precedence</h3>
<p>The last image in the input line comes out on top of the finished image stack. You might also need to use <i>-n</i> to note which value should not be copied into the destination image if it is not already defined as nodata.</p> 
<pre>gdal_merge -o merge.tif -n 0 image1.tif image2.tif image3.tif image4.tif
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
