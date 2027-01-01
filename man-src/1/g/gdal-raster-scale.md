---
title: "gdal-raster-scale(1)"
name: "gdal-raster-scale"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-scale/"
description: "gdal-raster-scale – Scale the values of the bands of a raster dataset"
---

<p>gdal-raster-scale – Scale the values of the bands of a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster scale [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Scale the values of the bands of a raster dataset.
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
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
  -b, --band &lt;BAND&gt;                                        Select band to restrict the scaling (1-based index)
  --input-min &lt;INPUT-MIN&gt;                                  Minimum value of the source range
                                                           Depends on --input-max
  --input-max &lt;INPUT-MAX&gt;                                  Maximum value of the source range
                                                           Depends on --input-min
  --output-min &lt;OUTPUT-MIN&gt;                                Minimum value of the destination range
                                                           Depends on --output-max
  --output-max &lt;OUTPUT-MAX&gt;                                Maximum value of the destination range
                                                           Depends on --output-min
  --exponent &lt;EXPONENT&gt;                                    Exponent to apply non-linear scaling with a power function
  --no-clip                                                Do not clip input values to [innput-min, input-max]
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster scale</b> can be used to rescale the input pixels values from the range <i>--input-min</i> to <i>--input-max</i> to the range <i>--output-min</i> to <i>--output-max</i>. It is also often necessary to reset the output datatype with the <i>--ot</i> switch. If omitted the output range is from the minimum value to the maximum value allowed for integer data types (for example from 0 to 255 for Byte output) or from 0 to 1 for floating-point data types. If omitted the input range is automatically computed from the source dataset. This may be a slow operation on a large source dataset, and if using it multiple times for several gdal_translate invocation, it might be beneficial to call <b>gdal raster edit --stats {source_dataset}</b> priorly to precompute statistics, for formats that support serializing statistics computations (GeoTIFF, VRT...) Source values are clipped to the range defined by <b>srcmin</b> and <b>srcmax</b>, unless <i>--no-clip</i> is set.</p>
<p>By default, the scaling is applied to all bands. It is possible to restrict it to a single band with <i>--band</i> and leave values of other bands unmodified.</p>
<p>This command is the reverse operation of <i>gdal raster unscale</i>.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Index (starting at 1) of the band to which the scaling must be only applied.</dd>
</dl><dl> 
<dt><b>--exponent &lt;EXPONENT&gt;</b></dt> 
<dd>Apply non-linear scaling with a power function. <b>exp_val</b> is the exponent of the power function (must be positive). This option must be used with the <i>--input-min</i> / <i>--input-max</i> / <i>--output-min</i> / <i>--output-max</i> options. <p>The scaled value <b>Dst</b> is calculated from the source value <b>Src</b> with the following formula:</p> <p> <br/> {Dst} = \left( {Dst}_{max} - {Dst}_{min} \right) \times \operatorname{max} \left( 0, \operatorname{min} \left( 1, \left( \frac{{Src} - {Src}_{min}}{{Src}_{max}-{Src}_{min}} \right)^{exp\_val} \right) \right) + {Dst}_{min}</p>   <p><b>NOTE:</b></p> </dd>
</dl> <p><i>gdal raster unscale</i> assumes linear scaling, and this cannot unscale values back to the original ones.</p><dl> 
<dt><b>--input-max &lt;MAX&gt;</b></dt> 
<dd>Maximum value of the source range. If not specified, it will be calculated from the source dataset. This option must be used together with <i>--input-min</i>.</dd>
</dl><dl> 
<dt><b>--input-min &lt;MIN&gt;</b></dt> 
<dd>Minimum value of the source range. If not specified, it will be calculated from the input dataset. This option must be used together with <i>--input-max</i>.</dd>
</dl><dl> 
<dt><b>--output-max &lt;MAX&gt;</b></dt> 
<dd>Maximum value of the output range. This option must be used together with <i>--output-min</i>.</dd>
</dl><dl> 
<dt><b>--output-min &lt;MIN&gt;</b></dt> 
<dd>Minimum value of the output range. This option must be used together with <i>--output-max</i>.</dd>
</dl><dl> 
<dt><b>--no-clip</b></dt> 
<dd>Disable clipping input values to the source range. Note that using this option with non-linear scaling with a non-integer exponent will cause input values lower than the minimum value of the source range to be mapped to not-a-number.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Rescale linearly values of a UInt16 dataset from [0,4095] to a Byte dataset [0,255]</h3> 
<pre>$ gdal raster scale --datatype Byte --input-min 0 --input-max 4095 uint16.tif byte.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
