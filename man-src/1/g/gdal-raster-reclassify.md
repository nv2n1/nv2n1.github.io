---
title: "gdal-raster-reclassify(1)"
name: "gdal-raster-reclassify"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-reclassify/"
description: "gdal-raster-reclassify – Reclassify a raster dataset"
---

<p>gdal-raster-reclassify – Reclassify a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster reclassify [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Reclassify values in a raster dataset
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
  -m, --mapping &lt;MAPPING&gt;                                  Reclassification mappings (or specify a @&lt;filename&gt; to point to a file containing mappings [required]
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster reclassify</b> reclassifies values in an input dataset. A file (or string) specifies the mapping of input pixel values or ranges to output files.</p>
<p>Ranges of values can be specified using brackets:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Notation</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[a,b]</b></td> <td>Closed interval, includes both <b>a</b> and <b>b</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>[a,b)</b></td> <td>Left-closed, right-open, includes <b>a</b> but excludes <b>b</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>(a,b]</b></td> <td>Left-open, right-closed, excludes <b>a</b> but includes <b>b</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>(a,b)</b></td> <td>Open interval, excludes both <b>a</b> and <b>b</b></td> </tr>
</table>
<p>An example file is shown below.</p> 
<pre># remap land cover types
0       = 10      # land
[2,4]   = 20      # freshwater
1       = 40      # ocean
(4,6]   = 50      # forest (excludes 4, includes 5 and 6)
NO_DATA = NO_DATA # leave NoData pixels unmodified
</pre>
<p>The <b>#</b> character indicates a comment that is ignored by the parser but can make the file easier to read.) In this case:</p> <ul> <li>input values of 0 will be output as 10</li> <li>input values between 2 and 4 (inclusive) will be output as 20</li> <li>input values of 1 will be output as 40</li> <li>input values between 5 and 6 will be output as 50 (4 is excluded)</li> <li>NoData values will be preserved as NoData</li>
</ul><p>The presence of any other values in the input will cause an error. If this is not desired, the input range <b>DEFAULT</b> can be used to specify an output value for pixels not covered by any other input range. These pixels may be converted unto NoData (<b>DEFAULT = NO_DATA</b>), some other constant value (e.g., <b>DEFAULT = 50</b>), or left unmodified (<b>DEFAULT = PASS_THROUGH</b>).</p> <p>[image] Raster dataset before (left) and after (right) reclassification with <b>gdal raster reclassify --mapping &quot;[1,3]= 101; [4, 5)= 102; 7=102; NO_DATA=103; DEFAULT=NO_DATA&quot;</b>..UNINDENT</p><p><b>NOTE:</b></p> <p><b>gdal raster reclassify</b> supports writing to VRT format; however, VRT files generated in this way can only be opened using GDAL 3.11 or greater.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-m, --mapping &lt;MAPPING&gt;</b></dt> 
<dd>A definition of mappings between input and output pixel values, as described above. The mappings may either be provided as text (with each entry separate by a semicolon), or they may be read from a file using <b>@filename.txt</b>.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3> 
<pre>$ gdal raster reclassify -m &quot;0=10; [2,4]=20; 1=40&quot; -i wbm.tif -o typ.tif
</pre>
<h2>AUTHOR</h2>
<p>Dan Baston &lt;dbaston@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
