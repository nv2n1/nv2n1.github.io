---
title: "gdal-raster-calc(1)"
name: "gdal-raster-calc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-calc/"
description: "gdal-raster-calc – Perform pixel-wise calculations on a raster"
---

<p>gdal-raster-calc – Perform pixel-wise calculations on a raster</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster calc [OPTIONS] &lt;INPUTS&gt;... &lt;OUTPUT&gt;
Perform raster algebra
Positional arguments:
  -i, --input &lt;INPUTS&gt;                                     Input raster datasets [1.. values] [required] [not available in pipelines]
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
  --no-check-crs                                           Do not check consistency of input coordinate reference systems
  --no-check-extent                                        Do not check consistency of input extents
  --propagate-nodata                                       Whether to set pixels to the output NoData value if any of the input pixels is NoData
  --calc &lt;CALC&gt;                                            Expression(s) to evaluate [1.. values] [required]
  --dialect &lt;DIALECT&gt;                                      Expression dialect. DIALECT=muparser|builtin (default: muparser)
  --flatten                                                Generate a single band output raster per expression, even if input datasets are multiband
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster calc</b> performs pixel-wise calculations on one or more input GDAL datasets. Calculations can be performed eagerly, writing results to a conventional raster format, or lazily, written as a set of derived bands in a <i>VRT (Virtual Dataset)</i>.</p>
<p>The list of input GDAL datasets can be specified at the end of the command line or put in a text file (one input per line) for very long lists. If more than one input dataset is used, it should be prefixed with a name by which it will be referenced in the calculation, e.g. <b>A=my_data.tif</b>. (If a single dataset is used, it will be referred to with the variable <b>X</b> in formulas.)</p>
<p>Starting with GDAL 3.12, it is also possible to use a <i>VRT C++ pixel function</i> (such a <b>sum</b>, <b>mean</b>, <b>min</b>, <b>max</b>) by specifying <i>--dialect</i> to <b>builtin</b>.</p>
<p>The inputs should have the same spatial reference system and should cover the same spatial extent but are not required to have the same spatial resolution. The spatial extent check can be disabled with <i>--no-check-extent</i>, in which case the inputs must have the same dimensions. The spatial reference system check can be disabled with <i>--no-check-crs</i>.</p>
<p>Since GDAL 3.12, this algorithm can be part of a <i>gdal pipeline</i> or <i>gdal raster pipeline</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--calc</b></dt> 
<dd>An expression to be evaluated using the <i>muparser</i> math parser library. The expression may refer to individual bands of each input (e.g., <b>X[1] + 3</b>) or it may be applied to all bands of an input (<b>X + 3</b>). <p>There are two methods by which an expression may be applied to multiple bands. In the default method, the expression is applied to each band individually, resulting in one output band for each input band. For example, with a three-band input <b>X</b>, the expression <b>--calc &quot;X+3&quot;</b> would be expanded into <b>--calc &quot;X[1]+3&quot; --calc &quot;X[2]+3&quot; --calc &quot;X[3]+3&quot;</b>. If the expression contains a reference to all bands of multiple inputs, those inputs must either have the same number of bands, or a single band. For example, if inputs <b>A</b> and <b>B</b> each have three bands, and input <b>C</b> has a single band, then the argument <b>--calc &quot;A + B + C&quot;</b> is equivalent to <b>--calc &quot;A[1] + B[1] + C[1]&quot; --calc &quot;A[2] + B[2] + C[1]&quot; --calc &quot;A[3] + B[3] + C[1]&quot;</b>. Similarly, <b>--calc &quot;sum(A,B,C)&quot;</b> would be expanded to <b>--calc &quot;sum(A[1], B[1], C[1]&quot; --calc &quot;sum(A[2], B[2], C[1])&quot; --calc &quot;sum(A[3], B[3], C[1])&quot;</b>.</p> <p>In the second method, which is enabled with <i>--flatten</i>, aggregate functions (<b>sum</b>, <b>avg</b>, <b>min</b>, and <b>max</b>) invoked on multiple bands will be applied to all bands in aggregate. In this case, <b>sum(A)</b> is expanded into <b>sum(A[1], A[2], A[3])</b>, and <b>sum(A,C)</b> is expanded into <b>sum(A[1], A[2], A[3], C[1])</b>. If the expression consists _only_ of aggregate functions, this will produce a single output band no matter how many input bands are present. However, if the expression contains a non-aggregate reference to all bands of an input, then one output band will still be produced for each input band. A simple example is the expression <b>A / sum(A)</b>, which would produce an N-band raster where each output band contains the input band's fraction of the total.</p> <p>Multiple calculations may be specified; output band(s) will be produced for each expression in the order they are provided.</p> <p>Input rasters will be converted to 64-bit floating point numbers before performing calculations.</p> <p>Starting with GDAL 3.12, it is also possible to use a <i>VRT C++ pixel function</i> (such a <b>sum</b>, <b>mean</b>, <b>min</b>, <b>max</b>) by specifying <i>--dialect</i> to <b>builtin</b>. Arguments to functions are passed within parentheses, like <b>sum(k=1)</b>, <b>min(propagateNoData=true)</b> or <b>interpolate_linear(t0=1,dt=1,t=10)</b>.</p> </dd>
</dl> <h3>Built-in variables</h3>
<p>The following built-in variables are available in expressions:</p> <ul> <li><b>_CENTER_X_</b>: X coordinate of the pixel center, expressed in the dataset CRS</li> <li><b>_CENTER_Y_</b>: Y coordinate of the pixel center, expressed in the dataset CRS</li> <li><b>NODATA</b>: The output <i>NoData</i> value, if any.</li>
</ul><p>These variables are useful for calculations that depend on spatial position, such as latitude-based corrections, solar angle approximations, or zonal masks.</p>
<p>See <i>Example 7</i> for a usage example.</p>
<p>Note: To work with longitude/latitude values, the input dataset must be in a geographic coordinate reference system (for example, EPSG:4326). <br/> <br/>
</p> <dl> 
<dt><b>--dialect muparser|builtin</b></dt> 
<dd>Added in version 3.12.  <p>Specify the expression engine used to interpret the value of <i>--calc</i>. The default is <b>muparser</b>.</p> </dd>
</dl><dl> 
<dt><b>--flatten</b></dt> 
<dd>Added in version 3.12.  <p>Generate a single band output raster per expression, even if input datasets are multiband.</p> <p>For the default muparser dialect, using the name of an input raster (let's say A) is equivalent to <b>A[1],A[2],...,A[n]</b>. Such syntax works with the <b>min</b>, <b>max</b>, <b>sum</b> and <b>avg</b> muparser functions.</p> <p>For example, let's consider 2 rasters A and B with 3bands each, then <b>--flatten --calc &quot;avg(A)-avg(B)&quot;</b> is equivalent to <b>--calc &quot;avg(A[1],A[2],A[3])-avg(B[1],B[2],B[3])&quot;</b></p> <p>And <b>--flatten --dialect=builtin --calc mean</b> will compute a single band with the average of all 4 input bands.</p> </dd>
</dl><dl> 
<dt><b>-i [&lt;name&gt;=]&lt;input&gt;</b></dt> 
<dd>Select an input dataset to be processed. If more than one input dataset is provided, each dataset must be prefixed with a name to which it will will be referenced in <i>--calc</i>.</dd>
</dl><dl> 
<dt><b>--no-check-extent</b></dt> 
<dd>Do not verify that the input rasters have the same spatial extent. The input rasters will instead be required to have the same dimensions. The geotransform of the first input will be assigned to the output.</dd>
</dl><dl> 
<dt><b>--no-check-crs</b></dt> 
<dd>Do not check the spatial reference systems of the inputs for consistency. All inputs will be assumed to have the spatial reference system of the first input, and this spatial reference system will be used for the output.</dd>
</dl><dl> 
<dt><b>--nodata</b></dt> 
<dd>Added in version 3.12.  <p>Set the NoData value for the output dataset. May be set to &quot;none&quot; to leave the NoData value undefined. If <i>--nodata</i> is not specified, <b>gdal raster calc</b> will use a NoData value from the first source dataset to have one.</p> </dd>
</dl><dl> 
<dt><b>--propagate-nodata</b></dt> 
<dd>Added in version 3.12.  <p>If set, a NoData value in any input dataset used an in expression will cause the output value to be NoData.</p> </dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Per-band sum of three files</h3> 
<pre>gdal raster calc -i &quot;A=file1.tif&quot; -i &quot;B=file2.tif&quot; -i &quot;C=file3.tif&quot; --calc &quot;A+B+C&quot; -o out.tif
</pre>
<h3>Example 2: Per-dataset average of all bands of each dataset</h3> 
<pre>gdal raster calc -i &quot;A=file1.tif&quot; -i &quot;B=file2.tif&quot; -i &quot;C=file3.tif&quot; --flatten --calc &quot;avg(A)&quot; --calc &quot;avg(B)&quot; --calc &quot;avg(C)&quot; -o out.tif
</pre>
<h3>Example 3: Per-band maximum of three files</h3> 
<pre>gdal raster calc -i &quot;A=file1.tif&quot; -i &quot;B=file2.tif&quot; -i &quot;C=file3.tif&quot; --calc &quot;max(A,B,C)&quot; -o out.tif
</pre>
<h3>Example 4: Setting values of zero and below to NaN</h3> 
<pre>gdal raster calc -i &quot;A=input.tif&quot; -o result.tif --calc=&quot;A &gt; 0 ? A : NaN&quot;
</pre>
<h3>Example 5: Compute the average (as a single band) of all bands of two input datasets</h3> 
<pre>gdal raster calc -i A=input1.tif -i B=input2.tif -o result.tif --flatten --calc=mean --dialect=builtin
</pre>
<h3>Example 6: Generate a masked aspect layer where the slope angle is greater than 2 degrees, using nested pipelines (since GDAL 3.12.1)</h3> 
<pre>gdal raster calc -i &quot;SLOPE=[ read dem.tif ! slope ]&quot; -i &quot;ASPECT=[ read dem.tif ! aspect ]&quot; -o result.tif --calc &quot;(SLOPE &gt;= 2) ? ASPECT : -9999&quot; --nodata -9999
</pre>
<h3>Example 7: Latitude-based calculation using _CENTER_Y_</h3> 
<pre>gdal raster calc -i A=input.tif \
    --calc=&quot;sin(_CENTER_Y_ * 0.0174533)&quot; \
    -o output.tif
</pre>
<h2>AUTHOR</h2>
<p>Dan Baston &lt;dbaston@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
