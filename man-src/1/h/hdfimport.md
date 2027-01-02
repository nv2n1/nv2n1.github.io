---
title: "hdfimport(1)"
name: "hdfimport"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdfimport/"
description: "hdfimport – imports ASCII or binary data into HDF"
---

<p>hdfimport – imports ASCII or binary data into HDF</p> <h2>SYNOPSIS</h2>
<pre><code>hdfimport
&lt;infile&gt; [ [-t[ype] output-type | -n] [ &lt;infile&gt; [-t[ype] output-type | -n] ... ] ] -o[utfile] outfile [-r[aster] [ras_opts ...]] [-f[loat]]</code></pre><h2>DESCRIPTION</h2>
<p><b>hdfimport</b> converts floating point data to HDF Scientific Data Set (SDS) and/or 8-bit Raster Image Set (RIS8) format, storing the results in an HDF file. The image data can be scaled about a mean value.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>infile(s)</i></dt> 
<dd>Name of the input file(s), containing a single two-dimensional or three-dimensional floating point array in either ASCII text, native floating point, native integer or HDF SDS format. If an HDF file is used for input, it must contain an SDS. The SDS need only contain a dimension record and the data, but if it also contains maximum and minimum values and/or scales for each axis, these will be used. If the input format is ASCII text or native floating point or native integer, see &quot;Notes&quot; below on how it must be organized.</dd> 
<dt><b>-t[ype]</b> <i>output-type</i></dt> 
<dd>Optionally used for every input ASCII file to specify the data type of the data-set to be written. If not specified default data type is 32-bit floating point. <i>output-type</i> can be any of the following: FP32 (default), FP64, INT32, INT16, INT8. It can be used only with ASCII files.</dd> 
<dt><b>-n</b></dt> 
<dd>This option is to be used only if the binary input file contains 64-bit floating point data and the default behaviour (default behaviour is to write it to a 32-bit floating point data-set) should be overridden to write it to a 64-bit floating point data-set.</dd> 
<dt><b>-t[ype]</b> <i>output-type</i></dt> 
<dd>Data from one or more input files are stored as one or more data sets and/or images in one HDF output file, &quot;<i>outfile</i>&quot;.</dd> 
<dt><b>-r[aster]</b></dt> 
<dd>Store output as a raster image set in the output file.</dd> 
<dt><b>-f[loat]</b></dt> 
<dd>Store output as a scientific data set in the output file. This is the default if the &quot;<b>-r</b>&quot; option is not specified.</dd> 
<dt>[ras_opts ...]</dt> 

</dl> <dl> 
<dt><b>-e[xpand]</b> <i>horiz</i> <i>vert</i> [<i>depth</i>]</dt> 
<dd>Expand float data via pixel replication to produce the image(s). &quot;<i>horiz</i>&quot; and &quot;<i>vert</i>&quot; give the horizontal and vertical resolution of the image(s) to be produced; and optionally, &quot;<i>depth</i>&quot; gives the number of images or depth planes (for 3D input data).</dd> 
<dt><b>-i[nterp]</b> <i>horiz</i> <i>vert</i> [<i>depth</i>]</dt> 
<dd>Apply bilinear, or trilinear, interpolation to the float data to produce the image(s). &quot;<i>horiz</i>&quot;, &quot;<i>vert</i>&quot;, and &quot;<i>depth</i>&quot; must be greater than or equal to the dimensions of the original dataset. If max and min are supplied in input file, this option clips values that are greater than max or less then min, setting them to the max and min, respectively.</dd> 
<dt><b>-p[alfile]</b> <i>palfile</i></dt> 
<dd>Store the palette with the image. Get the palette from &quot;<i>palfile</i>&quot;; which may be an HDF file containing a palette, or a file containing a raw palette.</dd> 
<dt><b>-m[ean]</b> <i>mean</i></dt> 
<dd>If a floating point mean value is given, the image will be scaled about the mean. The new extremes (newmax and newmin), as given by:  <pre>    newmax = mean + max(abs(max-mean), abs(mean-min))
    newmin = mean - max(abs(max-mean), abs(mean-min))
                    </pre> <p>will be equidistant from the mean value. If no mean value is given, then the mean will be:</p>  <pre>    0.5 * (max + min)
                    </pre> </dd>
</dl> <dl> 
<dt>Notes:</dt> 
<dd>If the input file format is ASCII text or native floating point or native integer(32-bit, 16-bit, 8-bit), it must have the following input fields:  <pre>format
nplanes
nrows
cols
max_value
min_value
[plane1 plane2 plane3 ...]
row1 row2 row3 ...
col1 col2 col3 ...
data1 data2 data3 ...
            </pre> <p>Where:</p> </dd>
</dl> <dl> 
<dt>format:</dt> 
<dd>Format designator (&quot;TEXT&quot;, &quot;FP32&quot;, &quot;FP64&quot;, &quot;IN32&quot;, &quot;IN16&quot;, &quot;IN08&quot;).</dd> 
<dt>nplanes, nrows, ncols:</dt> 
<dd>Dimensions are specified in the order slowest changing dimension first. ncols is dimension of the fastest changing dimension. (horizontal axis or X-axis in a 3D scale) nrows corresponds to dimension of the vertical axis or Y-axis in a 3D scale. nplanes corresponds to the slowest changing dimension i.e. dimension of the depth axis or the Z-axis in a 3D scale (&quot;1&quot; for 2D input).</dd> 
<dt>max_value:</dt> 
<dd>Maximum data value.</dd> 
<dt>min_value:</dt> 
<dd>Minimum data value.</dd> 
<dt>plane1, plane2, plane3, ...:</dt> 
<dd>Scales for depth axis.</dd> 
<dt>row1, row2, row3, ...:</dt> 
<dd>Scales for the vertical axis.</dd> 
<dt>col1, col2, col3, ...:</dt> 
<dd>Scales for the horizontal axis.</dd> 
<dt>data1, data2, data3, ...:</dt> 
<dd>The data ordered by rows, left to right and top to bottom; then optionally, ordered by planes, front to back.</dd>
</dl> <p>For FP32 and FP64 input format, &quot;format&quot;, &quot;nplanes&quot;, &quot;nrows&quot;, &quot;ncols&quot;, and &quot;nplanes&quot; are native integers; where &quot;format&quot; is the integer representation of the appropriate 4-character string (0x46503332 for &quot;FP32&quot; and 0x46503634 for &quot;FP64&quot;). The remaining input fields are composed of native 32-bit floating point values for FP32 input format, or native 64-bit floating point values for FP64 input format.</p>
<p>For IN32, IN16 and IN08 input format, &quot;format&quot;, &quot;nplanes&quot;, &quot;nrows&quot;, &quot;ncols&quot;, and &quot;nplanes&quot; are native integers; where &quot;format&quot; is the integer representation of the appropriate 4-character string. The remaining input fields are composed of native 32-bit integer values for IN32 input format, or native 16-bit integer values for IN16 input format or native 8-bit integer values for IN08 input format.</p> <h2>EXAMPLES</h2>
<p>Convert floating point data in &quot;<i>f1.txt</i>&quot; to SDS format, and store it as an SDS in HDF file &quot;<i>o1</i>&quot;:</p>

<pre><b>hdfimport</b> <i>f1.txt</i> <b>-o</b> <i>o1</i>
      </pre>
<p>Convert floating point data in &quot;<i>f2.hdf</i>&quot; to 8-bit raster format, and store it as an RIS8 in HDF file &quot;<i>o2</i>&quot;:</p>

<pre><b>hdfimport</b> <i>f2.hdf</i> <b>-o</b> <i>o2</i> <b>-r</b>
      </pre>
<p>Convert floating point data in &quot;<i>f3.bin</i>&quot; to 8-bit raster format and SDS format, and store both the RIS8 and the SDS in HDF file &quot;<i>o3</i>&quot;:</p>

<pre><b>hdfimport</b> <i>f3.bin</i> <b>-o</b> <i>o3</i> <b>-r</b> <b>-f</b>
      </pre>
<p>Convert floating point data in &quot;<i>f4</i>&quot; to a 500x600 raster image, and store the RIS8 in HDF file &quot;<i>o4</i>&quot;. Also store a palette from &quot;<i>palfile</i>&quot; with the image:</p>

<pre><b>hdfimport</b> <i>f4</i> <b>-o</b> <i>o4</i> <b>-r</b> <b>-e</b> <i>500 600</i> <b>-p</b> <i>palfile</i>
      </pre>
<p>Convert floating point data in &quot;<i>f5</i>&quot; to 200 planes of 500x600 raster images, and store the RIS8 in HDF file &quot;<i>o5</i>&quot;. Also scale the image data so that it is centered about a mean value of 10.0:</p>

<pre><b>hdfimport</b> <i>f5</i> <b>-o</b> <i>o5</i> <b>-r</b> <b>-i</b> <i>500 600 200</i> <b>-m</b> <i>10.0</i>
      </pre>
