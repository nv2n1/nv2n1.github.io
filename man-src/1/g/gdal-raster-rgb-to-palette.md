---
title: "gdal-raster-rgb-to-palette(1)"
name: "gdal-raster-rgb-to-palette"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-rgb-to-palette/"
description: "gdal-raster-rgb-to-palette – Convert a RGB image into a pseudo-color / paletted image."
---

<p>gdal-raster-rgb-to-palette – Convert a RGB image into a pseudo-color / paletted image.</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster rgb-to-palette [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Convert a RGB image into a pseudo-color / paletted image.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                       Mutually exclusive with --append
  --append                                             Append as a subdataset to existing output [not available in pipelines]
                                                       Mutually exclusive with --overwrite
  --color-count &lt;COLOR-COUNT&gt;                          Select the number of colors in the generated color table (default: 256)
  --color-map &lt;COLOR-MAP&gt;                              Color map filename
  --output-nodata &lt;OUTPUT-NODATA&gt;                      Output nodata value
  --no-dither                                          Disable Floyd-Steinberg dithering
  --bit-depth &lt;BIT-DEPTH&gt;                              Bit depth of color palette component (8 bit causes longer computation time). BIT-DEPTH=5|8 (default: 5)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster rgb-to-palette</b> computes an optimal pseudo-color table for a given RGB image using a median cut algorithm on a downsampled RGB histogram, unless a color table is provided with the <i>--color-map</i> option. Then it converts the image into a pseudo-colored image using the color table. This conversion utilizes by default Floyd-Steinberg dithering (error diffusion) to maximize output image visual quality.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--color-count &lt;COLOR-COUNT&gt;</b></dt> 
<dd>Select the number of colors in the generated color table. Defaults to 256. Must be between 2 and 256.</dd>
</dl><dl> 
<dt><b>--color-map &lt;FILENAME&gt;</b></dt> 
<dd>Extract the color table from &lt;FILENAME&gt; instead of computing it. Can be used to have a consistent color table for multiple files. The &lt;FILENAME&gt; must be either a raster file in a GDAL supported format with a palette or a color file in a supported format (.txt, QGIS .qml, QGIS .qlr).</dd>
</dl><dl> 
<dt><b>--output-nodata &lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Specifies the output nodata value, that will be used for input pixels at the source nodata value or that are transparent due to a mask band, such as an alpha band. The destination nodata value must be between 0 and 255. If there is a source nodata value or a dataset-wide mask band is attached to the source bands, and <i>--output-nodata</i> is not specified, it defaults to 0.</p> </dd>
</dl><dl> 
<dt><b>--no-dither</b></dt> 
<dd>Added in version 3.13.  <p>Disable Floyd-Steinberg dithering (error diffusion). This may be useful to improve the compression rate by avoiding the &quot;noise&quot; added by error diffusion.</p> </dd>
</dl><dl> 
<dt><b>--bit-depth 5|8</b></dt> 
<dd>Added in version 3.13.  <p>Bit depth of each of the output color table R, G, B component. The default value is 5, which means that each of the component is limited to 32 = 2 ^ 5 values. Setting bit depth to 8 increases the fidelity of the output color table at the expense of longer computation time.</p> </dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Convert a TIFF file into a paletted PNG image</p> 
<pre>$ gdal raster rgb-to-palette input.tif output.png
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
