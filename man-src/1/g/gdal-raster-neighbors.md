---
title: "gdal-raster-neighbors(1)"
name: "gdal-raster-neighbors"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-neighbors/"
description: "gdal-raster-neighbors – Compute the value of each pixel from its neighbors (focal statistics)"
---

<p>gdal-raster-neighbors – Compute the value of each pixel from its neighbors (focal statistics)</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster neighbors [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Compute the value of each pixel from its neighbors (focal statistics)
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
  -b, --band &lt;BAND&gt;                                        Input band (1-based index)
  --method &lt;METHOD&gt;                                        Method to combine weighed source pixels. METHOD=mean|sum|min|max|stddev|median|mode [may be repeated]
  --size &lt;SIZE&gt;                                            Neighborhood size
  --kernel &lt;KERNEL&gt;                                        Convolution kernel(s) to apply [1.. values] [required]
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64 (default: Float64)
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster neighbors</b> applies a <i>kernel (convolution matrix)</i> and a method to compute the target pixel value from a neighbourhood of the source pixel value.</p>
<p>At the top edge, the values of the first row are replicated to virtually extend the source window by a number of rows equal to the radius of the kernel. And similarly for the bottom, left and right edges. This strategy may potentially lead to unexpected results depending on the applied kernel.</p>
<p>For a given target cell, if the corresponding source value (the one at the center of the kernel) is nodata, the resulting pixel is nodata. For other source values in the neighborhood defined by the kernel, source nodata values are ignored.</p>
<p>This algorithm can be part of a <i>gdal pipeline</i> or <i>gdal raster pipeline</i>.</p> <p>[image] Raster dataset before (left) and after (right) summation with a 3x3 equal-weight kernel. NoData values are considered zero for the purpose of the summation. Edge cells are replicated where the kernel window extends beyond the edge of the dataset..UNINDENT</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--band &lt;BAND&gt;</b></dt> 
<dd>Source band number (indexing starts at one). If it is not specified, all input bands are used.</dd>
</dl><dl> 
<dt><b>--kernel</b></dt> 
<dd>Convolution kernel to apply to source pixels in a neighborhood of each pixel.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>either the name of a well-known kernel, among <b>edge1</b>, <b>edge2</b>, <b>sharpen</b>, <b>gaussian</b>, or <b>unsharp-masking</b>, corresponding to those <i>kernels (convolution matrix)</i>, with the addition of:</dd>
</dl> <ul> <li><b>equal</b> corresponding to a kernel with all coefficients at one kernel size can be any odd number between 3 and 99): <p> <br/> \begin{align} <br/> <br/> \begin{bmatrix} 1 &amp; 1 &amp; 1\\ 1 &amp; 1 &amp; 1 \\ 1 &amp; 1 &amp; 1 \end{bmatrix} \end{align}</p>   <p>For method <b>mean</b>, this corresponds to a box blur filter.</p> </li> <li><b>u</b> corresponding to an horizontal derivative with coefficients: <p> <br/> \begin{align} <br/> <br/> \begin{bmatrix} 0 &amp; 0 &amp; 0\\ -0.5 &amp; 0 &amp; 0.5 \\ 0 &amp; 0 &amp; 0 \end{bmatrix} \end{align}</p>   </li> <li><b>v</b> corresponding to a vertical derivative with coefficients: <p> <br/> \begin{align} <br/> <br/> \begin{bmatrix} 0 &amp; -0.5 &amp; 0\\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0.5 &amp; 0 \end{bmatrix} \end{align}</p>   </li>
</ul>

<p><b>edge1</b>, <b>edge2</b>, <b>sharpen</b>, <b>u</b> and <b>v</b> are only supported for a kernel size equal to 3.</p><p><b>gaussian</b> is supported for a kernel size equal to 3 or 5.</p>
<p><b>unsharp-masking</b> is supported for a kernel size equal to 5.</p>
<dl> 
<dt>•</dt> 
<dd>or the values of the coefficients of the kernel as a square matrix of width and height N, where N is an odd number, as <b>[[val00, val01, ..., val0N],[val10, val11, ..., val1N],...,[valN0, valN1, ..., valNN]]</b>. <p>If <i>--method</i> is set to <b>mean</b>, this has the effect of adding the sum of the (contributing, i.e. non nodata) weighted source pixels and dividing it by the sum of the coefficients in the kernel.</p> </dd>
</dl>
<p>If <i>--kernel</i> is specified several times, there will one output band for each combination of kernel and input band.</p><dl> 
<dt><b>--method sum|mean|min|max|stddev|median|mode</b></dt> 
<dd>Function to apply to the weighted source pixels in the neighborhood defined by the kernel. Defaults to <b>mean</b>, except when <i>--kernel</i> is set to <b>u</b>, <b>v</b>, <b>edge1</b>, <b>edge2</b>, or a user defined kernel whose sum of coefficients is zero, in which case <b>sum</b> is used.</dd>
</dl> <ul> <li><b>sum</b>: computes the sum of the value of contributing source pixels multiplied by the corresponding weight of the kernel. This corresponds to a kernel with un-normalized sum of coefficients.</li> <li><b>mean</b>: computes the average of the value of contributing source pixels multiplied by the corresponding weight of the kernel. This has the effect of normalizing kernel coefficients so their sum is one.</li> <li><b>min</b>: computes the minimum of the value of contributing source pixels multiplied by the corresponding weight of the kernel</li> <li><b>max</b>: computes the maximum of the value of contributing source pixels multiplied by the corresponding weight of the kernel</li> <li><b>stddev</b>: computes the standard deviation of the value of contributing source pixels multiplied by the corresponding weight of the kernel</li> <li><b>median</b>: computes the median of the value of contributing source pixels multiplied by the corresponding weight of the kernel</li> <li><b>mode</b> (majority): computes the most frequent of the value of contributing source pixels multiplied by the corresponding weight of the kernel</li>
</ul>
<dl> 
<dt><b>--nodata</b></dt> 
<dd>Set the NoData value for the output dataset. May be set to <b>none</b> to leave the NoData value undefined. If <i>--nodata</i> is not specified, <b>gdal raster neighbors</b> will use a NoData value from the first source dataset to have one.</dd>
</dl><dl> 
<dt><b>--size &lt;SIZE&gt;</b></dt> 
<dd>Size of the kernel. Odd number between 3 and 99. <p><b>NOTE:</b></p> </dd>
</dl> <p>Computation time is proportional to the square of the kernel size.</p><p>For kernels <b>edge1</b>, <b>edge2</b>, <b>sharpen</b>, <b>u</b>, <b>v</b>, <b>gaussian</b>, <b>equal</b>, defaults to 3.</p>
<p>For kernel <b>unsharp-masking</b>, defaults to 5.</p>
<p>For kernels specified through their coefficient values, it is deduced from the shape of the matrix.</p><h2>STANDARD OPTIONS</h2> <dl> 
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Compute the horizontal and vertical derivative of a single-band raster</h3> 
<pre>gdal raster neighbors --kernel u --kernel v in.tif uv.tif
</pre>
<h3>Example 2: Compute the average value around each pixel in a 3x3 neighborhood</h3> 
<pre>gdal raster neighbors --kernel equal --method mean in.tif mean.tif
</pre>
<h3>Example 3: Compute the maximum value around each pixel in a 5x5 neighborhood</h3> 
<pre>gdal raster neighbors --kernel equal --size 5 --method max in.tif max.tif
</pre>
<h3>Example 4: Compute a sharpen filter of a single-band raster, by manually specifying the kernel coefficients.</h3> 
<pre>gdal raster neighbors &quot;--kernel=[[0,-1,0],[-1,5,-1],[0,-1,0]]&quot; in.tif sharpen.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
