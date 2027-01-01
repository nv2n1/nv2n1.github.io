---
title: "gdal-raster-clean-collar(1)"
name: "gdal-raster-clean-collar"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-clean-collar/"
description: "gdal-raster-clean-collar – Clean the collar of a raster dataset, removing noise"
---

<p>gdal-raster-clean-collar – Clean the collar of a raster dataset, removing noise</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster clean-collar [OPTIONS] &lt;INPUT&gt; [&lt;OUTPUT&gt;]
Clean the collar of a raster dataset, removing noise.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster dataset [required]
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
  --update                                             Whether to open existing dataset in update mode
  --color &lt;COLOR&gt;                                      Transparent color(s): tuple of integer (like 'r,g,b'), 'black', 'white' (default: black) [may be repeated]
  --color-threshold &lt;COLOR-THRESHOLD&gt;                  Select how far from specified transparent colors the pixel values are considered transparent. (default: 15)
  --pixel-distance &lt;PIXEL-DISTANCE&gt;                    Number of consecutive transparent pixels that can be encountered before the giving up search inwards. (default: 2)
  --add-alpha                                          Adds an alpha band to the output dataset.
                                                       Mutually exclusive with --add-mask
  --add-mask                                           Adds a mask band to the output dataset.
                                                       Mutually exclusive with --add-alpha
  --algorithm &lt;ALGORITHM&gt;                              Algorithm to apply. ALGORITHM=floodfill|twopasses (default: floodfill)
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster clean-collar</b> scans a (8-bit) image and sets all pixels that are nearly or exactly black (the default), white or one or more custom colors around the collar to black or white. This is often used to &quot;fix up&quot; lossy compressed air photos so that color pixels can be treated as transparent when mosaicing. The output format must use lossless compression if either alpha band or mask band is not set.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--add-alpha</b></dt> 
<dd>Adds an alpha band to the output file. The alpha band is set to 0 in the image collar and to 255 elsewhere. This option is mutually exclusive with <i>--add-mask</i>.</dd>
</dl><dl> 
<dt><b>--add-mask</b></dt> 
<dd>Adds a mask band to the output file, The mask band is set to 0 in the image collar and to 255 elsewhere. This option is mutually exclusive with <i>--add-alpha</i>.</dd>
</dl><dl> 
<dt><b>--algorithm floodfill|twopasses</b></dt> 
<dd>Selects the algorithm to apply. <p><b>twopasses</b> uses a top-to-bottom pass followed by a bottom-to-top pass. It may miss with concave areas. The algorithm processes the image one scanline at a time. A scan &quot;in&quot; is done from either end setting pixels to black or white until at least &quot;non_black_pixels&quot; pixels that are more than &quot;dist&quot; gray levels away from black, white or custom colors have been encountered at which point the scan stops. The nearly black, white or custom color pixels are set to black or white. The algorithm also scans from top to bottom and from bottom to top to identify indentations in the top or bottom.</p> <p><b>floodfill</b> (default) uses the <i>Flood Fill</i> algorithm and will work with concave areas. It requires creating a temporary dataset and is slower than <b>twopasses</b>. When a non-zero value for <i>--pixel-distance</i> is used, <b>twopasses</b> is actually called as an initial step of <b>floodfill</b>.</p> </dd>
</dl><dl> 
<dt><b>--color &lt;c1&gt;,&lt;c2&gt;,&lt;c3&gt;...&lt;cn&gt;|black|white</b></dt> 
<dd>Search for pixels near the specified color. May be specified multiple times. When this option is specified, the pixels that are considered as the collar are set to 0, unless only white is specified, in which case there are set to 255.</dd>
</dl><dl> 
<dt><b>--color-threshold &lt;val&gt;</b></dt> 
<dd>Select how far from black, white or custom colors the pixel values can be and still considered near black, white or custom color. Defaults to 15.</dd>
</dl><dl> 
<dt><b>--pixel-distance &lt;val&gt;</b></dt> 
<dd>Number of consecutive transparent pixels that can be encountered before the giving up search inwards. Said otherwise, the collar will be extended by this number of pixels. Defaults to 2.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep + | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>If only an input dataset is specified, ask for it to be opened in update mode If an output dataset is specified, ask for it to be opened in update mode (this implies that it already exists). Note that updating an existing dataset may lead to file size increase if the dataset is compressed, and/or quality loss if lossy compression is used.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Edit in place a dataset using the default black color as the color of the collar</h3> 
<pre>$ gdal raster clean-collar --update my.tif
</pre>
<h3>Example 2: Create a new dataset, using black or white as the color of the collar, considering values in the [0,5] range as being considered black, and values in the [250,255] range to be white. It also adds an alpha band to the output dataset.</h3> 
<pre>$ gdal raster clean-collar --add-alpha --color=black --color=white --color-threshold=5 in.tif out.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
