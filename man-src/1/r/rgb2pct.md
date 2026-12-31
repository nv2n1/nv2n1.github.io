---

title: "rgb2pct(1)"
name: "rgb2pct"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgb2pct/"
description: "rgb2pct – Convert a 24bit RGB image to 8bit paletted."
---

<p>rgb2pct – Convert a 24bit RGB image to 8bit paletted.</p> <h2>SYNOPSIS</h2>
<pre><code>rgb2pct [--help] [--help-general] [--creation-option OPTION]
           [-n colors | -pct palette_file] [-of format] &lt;source_file&gt; &lt;dest_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This utility will compute an optimal pseudo-color table for a given RGB image using a median cut algorithm on a downsampled RGB histogram. Then it converts the image into a pseudo-colored image using the color table. This conversion utilizes Floyd-Steinberg dithering (error diffusion) to maximize output image visual quality.</p>
<p><b>NOTE:</b></p> <p>rgb2pct is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster rgb-to-palette</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-n &lt;color&gt;</b></dt> 
<dd>Select the number of colors in the generated color table. Defaults to 256. Must be between 2 and 256.</dd>
</dl><dl> 
<dt><b>--creation-option OPTION</b></dt> 
<dd>Optional creation parameters for the GeoTIFF driver, for example &quot;COMPRESS=LZW&quot;. Can be specified multiple times.</dd>
</dl><dl> 
<dt><b>-pct &lt;palette_file&gt;</b></dt> 
<dd>Extract the color table from &lt;palette_file&gt; instead of computing it. Can be used to have a consistent color table for multiple files. The &lt;palette_file&gt; must be either a raster file in a GDAL supported format with a palette or a color file in a supported format (txt, qml, qlr).</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name. Only output formats supporting pseudo-color tables should be used.</dd>
</dl><dl> 
<dt><b>&lt;source_file&gt;</b></dt> 
<dd>The input RGB file.</dd>
</dl><dl> 
<dt><b>&lt;dest_file&gt;</b></dt> 
<dd>The output pseudo-colored file that will be created.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLE</h2>
<p>If it is desired to hand create the palette, likely the simplest text format is the GDAL VRT format. In the following example a VRT was created in a text editor with a small 4 color palette with the RGBA colors 238/238/238/255, 237/237/237/255, 236/236/236/255 and 229/229/229/255.</p> 
<pre>$ rgb2pct -pct palette.vrt rgb.tif pseudo-colored.tif
$ more &lt; palette.vrt
&lt;VRTDataset rasterXSize=&quot;226&quot; rasterYSize=&quot;271&quot;&gt;
    &lt;VRTRasterBand dataType=&quot;Byte&quot; band=&quot;1&quot;&gt;
        &lt;ColorInterp&gt;Palette&lt;/ColorInterp&gt;
        &lt;ColorTable&gt;
        &lt;Entry c1=&quot;238&quot; c2=&quot;238&quot; c3=&quot;238&quot; c4=&quot;255&quot;/&gt;
        &lt;Entry c1=&quot;237&quot; c2=&quot;237&quot; c3=&quot;237&quot; c4=&quot;255&quot;/&gt;
        &lt;Entry c1=&quot;236&quot; c2=&quot;236&quot; c3=&quot;236&quot; c4=&quot;255&quot;/&gt;
        &lt;Entry c1=&quot;229&quot; c2=&quot;229&quot; c3=&quot;229&quot; c4=&quot;255&quot;/&gt;
        &lt;/ColorTable&gt;
    &lt;/VRTRasterBand&gt;
&lt;/VRTDataset&gt;
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
