---

title: "nearblack(1)"
name: "nearblack"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nearblack/"
description: "nearblack – Convert nearly black/white borders to black."
---

<p>nearblack – Convert nearly black/white borders to black.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: nearblack [--help] [--long-usage] [--help-general]
                 [-of &lt;output_format&gt;] [--quiet] [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
                 [-o &lt;output_file&gt;]
                 [[-white]|[-color &lt;c1,c2,c3...cn&gt;]...]
                 [-nb &lt;non_black_pixels&gt;] [-near &lt;dist&gt;] [-setalpha] [-setmask]
                 [-alg floodfill|twopasses]
                 &lt;input_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This utility will scan an image and try to set all pixels that are nearly or exactly black, white or one or more custom colors around the collar to black or white. This is often used to &quot;fix up&quot; lossy compressed air photos so that color pixels can be treated as transparent when mosaicing. The output format must use lossless compression if either alpha band or mask band is not set.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster clean-collar</i>.</p>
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
<dt><b>-o &lt;outfile&gt;</b></dt> 
<dd>The name of the output file to be created.</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name (GTiff for GeoTIFF for example).</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Passes a creation option to the output format driver. Multiple <i>-co</i> options may be listed. See <i>Raster drivers</i> format specific documentation for legal creation options for each format. <p>Only valid when creating a new file</p> </dd>
</dl><dl> 
<dt><b>-white</b></dt> 
<dd>Search for nearly white (255) pixels instead of nearly black pixels.</dd>
</dl><dl> 
<dt><b>-color &lt;c1&gt;,&lt;c2&gt;,&lt;c3&gt;...&lt;cn&gt;</b></dt> 
<dd>Search for pixels near the specified color. May be specified multiple times. When -color is specified, the pixels that are considered as the collar are set to 0.</dd>
</dl><dl> 
<dt><b>-near &lt;dist&gt;</b></dt> 
<dd>Select how far from black, white or custom colors the pixel values can be and still considered near black, white or custom color. Defaults to 15.</dd>
</dl><dl> 
<dt><b>-nb &lt;non_black_pixels&gt;</b></dt> 
<dd>number of consecutive non-black pixels that can be encountered before the giving up search inwards. Defaults to 2.</dd>
</dl><dl> 
<dt><b>-setalpha</b></dt> 
<dd>Adds an alpha band if the output file is specified and the input file has 3 bands, or sets the alpha band of the output file if it is specified and the input file has 4 bands, or sets the alpha band of the input file if it has 4 bands and no output file is specified. The alpha band is set to 0 in the image collar and to 255 elsewhere.</dd>
</dl><dl> 
<dt><b>-setmask</b></dt> 
<dd>Adds a mask band to the output file, or adds a mask band to the input file if it does not already have one and no output file is specified. The mask band is set to 0 in the image collar and to 255 elsewhere.</dd>
</dl><dl> 
<dt><b>-alg twopasses|floodfill</b></dt> 
<dd>Added in version 3.8.  <p>Selects the algorithm to apply.</p> <p><b>twopasses</b> uses a top-to-bottom pass followed by a bottom-to-top pass. This is the only algorithm implemented before GDAL 3.8. It may miss with concave areas. The algorithm processes the image one scanline at a time. A scan &quot;in&quot; is done from either end setting pixels to black or white until at least &quot;non_black_pixels&quot; pixels that are more than &quot;dist&quot; gray levels away from black, white or custom colors have been encountered at which point the scan stops. The nearly black, white or custom color pixels are set to black or white. The algorithm also scans from top to bottom and from bottom to top to identify indentations in the top or bottom.</p> <p><b>floodfill</b> (added in GDAL 3.8) uses the <i>Flood Fill</i> algorithm and will work with concave areas. It requires creating a temporary dataset and is slower than <b>twopasses</b>. When a non-zero value for <i>-nb</i> is used, <b>twopasses</b> is actually called as an initial step of <b>floodfill</b>.</p> </dd>
</dl><dl> 
<dt><b>&lt;infile&gt;</b></dt> 
<dd>The input file. Any GDAL supported format, any number of bands, normally 8bit Byte bands.</dd>
</dl><p>The processing is all done in 8bit (Bytes).</p>
<p>If the output file is omitted, the processed results will be written back to the input file - which must support update.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALNearblack()</i>.</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
