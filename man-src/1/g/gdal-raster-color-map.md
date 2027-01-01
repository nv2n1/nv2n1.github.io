---
title: "gdal-raster-color-map(1)"
name: "gdal-raster-color-map"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-color-map/"
description: "gdal-raster-color-map – Generate a RGB or RGBA dataset from a single band, using a color map"
---

<p>gdal-raster-color-map – Generate a RGB or RGBA dataset from a single band, using a color map</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster color-map [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Generate a RGB or RGBA dataset from a single band, using a color map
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
  -b, --band &lt;BAND&gt;                                    Input band (1-based index) (default: 1)
  --color-map &lt;COLOR-MAP&gt;                              Color map filename
  --add-alpha                                          Adds an alpha mask band to the destination.
  --color-selection &lt;COLOR-SELECTION&gt;                  How to compute output colors from input values. COLOR-SELECTION=interpolate|exact|nearest (default: interpolate)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster color-map</b> generates a RGB or RGBA dataset from a single band, using a color map, either attached directly to a raster band, or from an external text file. It is typically used to create <i>hypsometric</i> maps from a DEM.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--add-alpha</b></dt> 
<dd>Adds an alpha mask band to the output.</dd>
</dl><dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Index (starting at 1) of the band to process.</dd>
</dl><dl> 
<dt><b>--color-map &lt;COLOR-MAP&gt;</b></dt> 
<dd>Color map filename containing the association between various raster values and the corresponding wished color. <p>This option must be specified if the input raster band has no attached color table.</p> <p>The text-based color configuration file generally contains 4 columns per line: the raster value and the corresponding Red, Green, Blue component (between 0 and 255). The raster value can be any floating point value, or the <b>nv</b> keyword for the nodata value. The raster can also be expressed as a percentage: 0% being the minimum value found in the raster, 100% the maximum value.</p> <p>An extra column can be optionally added for the alpha component. If it is not specified, full opacity (255) is assumed.</p> <p>Various field separators are accepted: comma, tabulation, spaces, ':'.</p> <p>Common colors used by GRASS can also be specified by using their name, instead of the RGB triplet. The supported list is: white, black, red, green, blue, yellow, magenta, cyan, aqua, grey/gray, orange, brown, purple/violet and indigo.</p> </dd>
</dl> <p>GMT <b>.cpt</b> palette files are also supported (COLOR_MODEL = RGB only).</p><p>Note: the syntax of the color configuration file is derived from the one supported by GRASS r.colors utility. ESRI HDR color table files (.clr) also match that syntax. The alpha component and the support of tab and comma as separators are GDAL specific extensions.</p>
<p>For example:</p> 
<pre>3500   white
2500   235:220:175
50%   190 185 135
700    240 250 150
0      50  180  50
nv     0   0   0   0
</pre>
<p>To implement a &quot;round to the floor value&quot; mode, the raster value can be duplicate with a new value being slightly above the threshold. For example to have red in [0,10], green in ]10,20] and blue in ]20,30]:</p> 
<pre>0       red
10      red
10.001  green
20      green
20.001  blue
30      blue
</pre>
<dl> 
<dt><b>--color-selection interpolate|exact|nearest</b></dt> 
<dd>How to compute output colors from input values:</dd>
</dl> <ul> <li><b>interpolate</b> (default): apply linear interpolation when a raster value falls between two entries of the color map.</li> <li><b>exact</b>: only input raster values matching exacting an entry of the color map will be colorized. If none matching color entry is found, the &quot;0,0,0,0&quot; RGBA quadruplet will be used.</li> <li><b>nearest</b>: input raster values will be assigned the entry of the color map that is the closest.</li>
</ul>
<p><b>NOTE:</b></p> <p>This option is only taken into account when <i>--color-map</i> is specified.</p><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Generates a RGB dataset from a DTED0 file using an external color map</h3> 
<pre>$ gdal raster color-map --color-map=color-map.txt n43.dt0 out.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
