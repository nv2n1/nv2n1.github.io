---

title: "gdal_calc(1)"
name: "gdal_calc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_calc/"
description: "gdal_calc – Command line raster calculator with numpy syntax."
---

<p>gdal_calc – Command line raster calculator with numpy syntax.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_calc [--help] [--help-general]
             --calc=expression --outfile=&lt;out_filename&gt; [-A &lt;filename&gt;]
             [--A_band=&lt;n&gt;] [-B...-Z &lt;filename&gt;] [&lt;other_options&gt;]</code></pre><p>DESCRIPTION</p><p>Command line raster calculator with numpy syntax. Use any basic arithmetic supported by numpy arrays such as +, -, *, and / along with logical operators such as &gt;. Note that all files must have the same dimensions (unless the --extent option is used), but no projection checking is performed (unless the --projectionCheck option is used).</p><p>NOTE:</p><p>gdal_calc is a Python utility, and is only available if GDAL Python bindings are available.</p><p>TIP:</p><p>Equivalent in new "gdal" command line interface:</p><p>See gdal raster calc.</p><dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>--calc=&lt;expression&gt;</b></dt> 
<dd>Calculation in numpy syntax using <b>+</b>, <b>-</b>, <b>/</b>, <b>*</b>, or any numpy array functions (i.e. <b>log10()</b>). Multiple <i>--calc</i> options can be listed to produce a multiband file (GDAL &gt;= 3.2). See <i>Example 10</i>.</dd>
</dl><dl> 
<dt><b>-A &lt;filename&gt;</b></dt> 
<dd>Input GDAL raster file, you can use any letter (a-z, A-Z). (lower case supported since GDAL 3.3) <p>A letter may be repeated, or several values (separated by space) can be provided (GDAL &gt;= 3.3). The effect will be to create a 3D numpy array. Since GDAL 3.5, wildcard exceptions (using ?, *) are supported for all shells/platforms. In such a case, the calculation formula must use this input as a 3D array and must return a 2D array (see <i>Example 3</i>). If the calculation does not return a 2D array an error will be generated.</p> </dd>
</dl><dl> 
<dt><b>--A_band=&lt;n&gt;</b></dt> 
<dd>Number of raster band for file A (default 1).</dd>
</dl><dl> 
<dt><b>--outfile=&lt;filename&gt;</b></dt> 
<dd>Output file to generate or fill.</dd>
</dl><dl> 
<dt><b>--NoDataValue=&lt;value&gt;</b></dt> 
<dd>Output NoDataValue (default datatype specific value). To indicate not setting a NoDataValue use --NoDataValue=none (GDAL &gt;= 3.3) <p><b>NOTE:</b></p> </dd>
</dl><p>Using the Python API: None value will indicate default datatype specific value. 'none' value will indicate not setting a NoDataValue.</p><dl> 
<dt><b>--hideNoData</b></dt> 
<dd>Added in version 3.3.  <p>Ignores the input bands NoDataValue. By default, the input bands NoDataValue are not participating in the calculation. By setting this setting - no special treatment will be performed on the input NoDataValue. and they will be participating in the calculation as any other value. The output will not have a set NoDataValue, unless you explicitly specified a specific value by setting --NoDataValue=&lt;value&gt;.</p> </dd>
</dl><dl> 
<dt><b>--type=&lt;datatype&gt;</b></dt> 
<dd>Output datatype, must be one of [<b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float64</b>, <b>Float32</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat64</b>, <b>CFloat32</b>]. <p><b>NOTE:</b></p> </dd>
</dl><p>Despite the datatype set using --type, when doing intermediate arithmetic operations using operands of the same type, the operation result will honor the original datatype. This may lead into unexpected results in the final result.</p><p>NOTE:</p><p>UInt64, Int64, CInt16, CInt32, CFloat32, CFloat64 have been added in GDAL 3.5.3 Int8 has been added in GDAL 3.7</p><dl> 
<dt><b>--format=&lt;gdal_format&gt;</b></dt> 
<dd>GDAL format for output file.</dd>
</dl><dl> 
<dt><b>--color-table=&lt;filename&gt;</b></dt> 
<dd>Allows specifying a filename of a color table (or a ColorTable object) (with Palette Index interpretation) to be used for the output raster. Supported formats: txt (i.e. like gdaldem, but color names are not supported), qlr, qml (i.e. exported from QGIS)</dd>
</dl><dl> 
<dt><b>--extent=&lt;option&gt;</b></dt> 
<dd>Added in version 3.3.  <p>This option determines how to handle rasters with different extents. This option is mutually exclusive with the <i>projwin</i> option, which is used for providing a custom extent.</p> <p>For all the options below the pixel size (resolution) and SRS (Spatial Reference System) of all the input rasters must be the same.</p> <p><b>ignore</b> (default) - only the dimensions of the rasters are compared. if the dimensions do not agree the operation will fail.</p> <p><b>fail</b> - the dimensions and the extent (bounds) of the rasters must agree, otherwise the operation will fail.</p> <p><b>union</b> - the extent (bounds) of the output will be the minimal rectangle that contains all the input extents.</p> <p><b>intersect</b> - the extent (bounds) of the output will be the maximal rectangle that is contained in all the input extents.</p> </dd>
</dl><dl> 
<dt><b>--projwin &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>Added in version 3.3.  <p>This option provides a custom extent for the output, it is mutually exclusive with the <i>extent</i> option.</p> </dd>
</dl><dl> 
<dt><b>--projectionCheck</b></dt> 
<dd>Added in version 3.3.  <p>By default, no projection checking will be performed. By setting this option, if the projection is not the same for all bands then the operation will fail.</p> </dd>
</dl><dl> 
<dt><b>--creation-option=&lt;option&gt;</b></dt> 
<dd>Passes a creation option to the output format driver. Multiple options may be listed. See format specific documentation for legal creation options for each format.</dd>
</dl><dl> 
<dt><b>--co=&lt;option&gt;</b></dt> 
<dd>The same as <i>creation-option</i>.</dd>
</dl><dl> 
<dt><b>--allBands=[a-z, A-Z]</b></dt> 
<dd>Apply the expression to all bands of a given raster. When <i>--allBands</i> is used, <i>--calc</i> may be specified only once. See <i>Example 11</i> and <i>Example 12</i>.</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite output file if it already exists. Overwriting must be understood here as deleting and recreating the file from scratch. Note that if this option is <i>not</i> specified and the output file already exists, it will be updated in place.</dd>
</dl><dl> 
<dt><b>--debug</b></dt> 
<dd>Print debugging information.</dd>
</dl><dl> 
<dt><b>--quiet</b></dt> 
<dd>Suppress progress messages.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>PYTHON OPTIONS</h2>
<p>Added in version 3.3.</p>

<p>The following options are available by using the Python interface of <b>gdal_calc</b>. They are not available using the command prompt.</p> <dl> 
<dt><b>user_namespace</b></dt> 
<dd>A dictionary of custom functions or other names to be available for use in the Calc expression.</dd>
</dl><dl> 
<dt><b>return_ds</b></dt> 
<dd>If enabled, the output dataset will be returned from the function and not closed.</dd>
</dl><dl> 
<dt><b>color_table</b></dt> 
<dd>Allows specifying a ColorTable object (with Palette Index interpretation) to be used for the output raster.</dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1: Average of two files</h3> 
<pre>gdal_calc -A input1.tif -B input2.tif --outfile=result.tif --calc=&quot;(A+B)/2&quot;
</pre>
<p><b>CAUTION:</b></p> <p>If A and B inputs both have integer data types, integer division will be performed. To avoid this, you can convert one of the operands to a floating point type before the division operation.</p> 
<pre>gdal_calc -A input.tif -B input2.tif --outfile=result.tif --calc=&quot;(A.astype(numpy.float64) + B) / 2&quot;
</pre>
<h3>Example 2: Summing three files</h3> 
<pre>gdal_calc -A input1.tif -B input2.tif -C input3.tif --outfile=result.tif --calc=&quot;A+B+C&quot;
</pre>
<h3>Example 3: Combining three files into a 3D array and summing</h3> 
<pre>gdal_calc -A input1.tif -A input2.tif -A input3.tif --outfile=result.tif --calc=&quot;numpy.sum(A,axis=0)&quot;.
</pre>
<h3>Example 4: Average of three files</h3> 
<pre>gdal_calc -A input1.tif -B input2.tif -C input3.tif --outfile=result.tif --calc=&quot;(A+B+C)/3&quot;
</pre>
<h3>Example 5: Average of three files, using 3D array</h3> 
<pre>gdal_calc -A input1.tif input2.tif input3.tif --outfile=result.tif --calc=&quot;numpy.average(a,axis=0)&quot;.
</pre>
<h3>Example 6: Maximum of three files</h3> 
<pre>gdal_calc -A input1.tif -B input2.tif -C input3.tif --outfile=result.tif --calc=&quot;numpy.max((A,B,C),axis=0)&quot;
</pre>
<h3>Example 7: Maximum of three files, using a 3D array</h3> 
<pre>gdal_calc -A input1.tif input2.tif input3.tif --outfile=result.tif --calc=&quot;numpy.max(A,axis=0)&quot;
</pre>
<h3>Example 8: Setting values of zero and below to NODATA</h3> 
<pre>gdal_calc -A input.tif --outfile=result.tif --calc=&quot;A*(A&gt;0)&quot; --NoDataValue=0
</pre>
<h3>Example 9: Using logical operator to keep a range of values from input</h3> 
<pre>gdal_calc -A input.tif --outfile=result.tif --calc=&quot;A*logical_and(A&gt;100,A&lt;150)&quot;
</pre>
<h3>Example 10: Performing two calculations and storing results in separate bands</h3> 
<pre>gdal_calc -A input.tif --A_band=1 -B input.tif --B_band=2 \
  --outfile=result.tif --calc=&quot;(A+B)/2&quot; --calc=&quot;B*logical_and(A&gt;100,A&lt;150)&quot;
</pre>
<h3>Example 11: Add a raster to each band in a 3-band raster</h3> 
<pre>gdal_calc -A 3band.tif -B 1band.tif --outfile result.tif --calc &quot;A+B&quot; --allBands A
</pre>
<p>The result will have three bands, where each band contains the values of <b>1band.tif</b> added to the corresponding band in <b>3band.tif</b>.</p> <h3>Example 12: Add two three-band rasters</h3> 
<pre>gdal_calc -A 3band_a.tif -B 3band_b.tif --outfile result.tif --calc &quot;A+B&quot; --allBands A --allBands B
</pre>
<p>The result will have three bands, where each band contains the values of the corresponding band of <b>3band_a.tif</b> added to the corresponding band of <b>3band_b.tif</b>.</p> <h2>AUTHOR</h2>
<p>Chris Yesson &lt;chris dot yesson at ioz dot ac dot uk&gt;, Etienne Tourigny &lt;etourigny dot dev at gmail dot com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
