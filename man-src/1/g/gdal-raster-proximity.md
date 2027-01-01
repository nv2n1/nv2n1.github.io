---
title: "gdal-raster-proximity(1)"
name: "gdal-raster-proximity"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-proximity/"
description: "gdal-raster-proximity – Produces a raster proximity map"
---

<p>gdal-raster-proximity – Produces a raster proximity map</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster proximity [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Produces a raster proximity map.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                      Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                    Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                               Display help message and exit
  --json-usage                                             Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                   Configuration option [may be repeated]
  -q, --quiet                                              Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;      Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                    Creation option [may be repeated] [not available in pipelines]
  --overwrite                                              Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                           Mutually exclusive with --append
  --append                                                 Append as a subdataset to existing output [not available in pipelines]
                                                           Mutually exclusive with --overwrite
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64|Byte|UInt16|Int16|UInt32|Int32|Float32|Float64 (default: Float32)
  -b, --band &lt;BAND&gt;                                        Input band (1-based index)
  --target-values &lt;TARGET-VALUES&gt;                          Target pixel values [may be repeated]
  --distance-units &lt;DISTANCE-UNITS&gt;                        Distance units. DISTANCE-UNITS=pixel|geo (default: pixel)
  --max-distance &lt;MAX-DISTANCE&gt;                            Maximum distance. The nodata value will be used for pixels beyond this distance (default: 0)
  --fixed-value &lt;FIXED-VALUE&gt;                              Fixed value for the pixels that are within the maximum distance (instead of the actual distance) (default: 0)
  --nodata &lt;NODATA&gt;                                        Specify a nodata value to use for pixels that are beyond the maximum distance
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster proximity</b> generates a raster proximity map indicating the Cartesian distance from the center of each pixel to the center of the nearest pixel identified as a target pixel. Target pixels are those in the source raster for which the raster pixel value is in the set of target pixel values.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p>
<p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Input band (1-based index)</dd>
</dl><dl> 
<dt><b>--distance-units &lt;pixel|geo&gt;</b></dt> 
<dd>Units for the distance. If <i>geo</i> is specified, the distance will be calculated in georeferenced units (meters or degrees) using the pixel size of the input raster. Otherwise, the distance is interpreted in pixels.</dd>
</dl><dl> 
<dt><b>--fixed-value &lt;FIXED-VALUE&gt;</b></dt> 
<dd>Define a fixed value to be written to output pixels that are within <i>--max-distance</i> from the target pixels, instead of the actual distance.</dd>
</dl><dl> 
<dt><b>--max-distance &lt;MAX-DISTANCE&gt;</b></dt> 
<dd>Maximum distance to search for a target pixel. The NoData value will be output if no target pixel is found within this distance. Distance is interpreted in pixels unless <i>--distance-units geo</i> is specified.</dd>
</dl><dl> 
<dt><b>--nodata &lt;NODATA&gt;</b></dt> 
<dd>Nodata value for the output raster. If not specified, the NoData value of the input band will be used. If the output band does not have a NoData value, then the value 65535 will be used for floating point output types and the maximum value that can be stored will be used for the integer output types.</dd>
</dl><dl> 
<dt><b>--target-values &lt;TARGET-VALUES&gt;</b></dt> 
<dd>A single value or a comma separated list of target pixel values in the source image to be considered target pixels. If not specified, all non-zero pixels will be considered target pixels.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Append input raster as a new subdataset to an existing output file. Only works with drivers that support adding subdatasets such as <i>GTiff -- GeoTIFF File Format</i> and <i>GPKG -- GeoPackage raster</i> This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;</b></dt> 
<dd>Output data type among <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>Float32</b>, <b>Float64</b>, <b>CFloat32</b>, <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3> <dl> 
<dt><b>title</b></dt> 
<dd>Proximity map of a raster with max distance of 3 pixels</dd>
</dl> 
<pre>$ gdal raster proximity --max-distance 3  input.tif output.tif
</pre>
<h2>AUTHOR</h2>
<p>Alessandro Pasotti &lt;elpaso@itopen.it&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
