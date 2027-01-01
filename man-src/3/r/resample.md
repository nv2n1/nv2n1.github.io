---
title: "Resample(3)"
name: "resample"
section: "3"
letter: "r"
url: "/docs/linux/man/3-resample/"
description: "vpResample, vpResample2D, vpResample3D – resample an array"
---

<p>vpResample, vpResample2D, vpResample3D – resample an array</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpResample(vpc, num_dimens, src_dimens, dst_dimens, src_strides, dst_strides, element_type, src_array, dst_array)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>num_dimens;</i></dd> 
 
<dd>int <i>*src_dimens, *dst_dimens;</i></dd> 
 
<dd>int <i>*src_strides, *dst_strides;</i></dd> 
 
<dd>int <i>element_type;</i></dd> 
 
<dd>void <i>*src_array, *dst_array;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpResample2D(src_array, src_x, src_y, dst_array, dst_x, dst_y, element_type, filter_type)</code></pre><dl> 
 
<dd>void *<i>src_array;</i></dd> 
 
<dd>int <i>src_x, src_y;</i></dd> 
 
<dd>void *<i>dst_array;</i></dd> 
 
<dd>int <i>dst_x, dst_y;</i></dd> 
 
<dd>int <i>element_type;</i></dd> 
 
<dd>int <i>filter_type;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpResample3D(src_array, src_x, src_y, src_z, dst_array, dst_x, dst_y, dst_z, element_type, filter_type)</code></pre><dl> 
 
<dd>void *<i>src_array;</i></dd> 
 
<dd>int <i>src_x, src_y, src_z;</i></dd> 
 
<dd>void *<i>dst_array;</i></dd> 
 
<dd>int <i>dst_x, dst_y, dst_z;</i></dd> 
 
<dd>int <i>element_type;</i></dd> 
 
<dd>int <i>filter_type;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>num_dimens</i></dt> 
<dd>Number of dimensions in the input and output arrays.</dd> 
<dt><i>src_dimens</i></dt> 
<dd>Array containing the dimensions of the input array.</dd> 
<dt><i>dst_dimens</i></dt> 
<dd>Array containing the dimensions of the output array.</dd> 
<dt><i>src_strides</i></dt> 
<dd>Array containing the strides for each dimension of the input array.</dd> 
<dt><i>dst_strides</i></dt> 
<dd>Array containing the strides for each dimension of the output array.</dd> 
<dt><i>element_type</i></dt> 
<dd>Constant specifying the data type of the array elements (VP_UCHAR, VP_USHORT, VP_FLOAT).</dd> 
<dt><i>src_array</i></dt> 
<dd>Input array containing input data.</dd> 
<dt><i>dst_array</i></dt> 
<dd>Output array for result data.</dd> 
<dt><i>src_x, src_y, src_z</i></dt> 
<dd>Dimensions of the input array.</dd> 
<dt><i>dst_x, dst_y, dst_z</i></dt> 
<dd>Dimensions of the result array.</dd> 
<dt><i>filter_type</i></dt> 
<dd>Constant specifying one of the predefined filters (VP_BOX_FILTER, VP_LINEAR_FILTER, VP_GAUSSIAN_FILTER, VP_BSPLINE_FILTER, VP_MITCHELL_FILTER).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpResample</b> is used to resample an array to a new grid with a different resolution. It can be used to scale up or decimate an array of volume data, for instance. An arbitrary separable space-invariant resampling filter can be specified via a lookup table containing filter weights. The input array may have an arbitrary number of dimensions, but on each call to <b>vpResample</b> only one dimension of the array is resampled. To scale all dimensions call the routine once for each dimension. Transformations other than scales (e.g. rotations and shears) are not supported by these routines.</p>
<p>The routines <b>vpResample2D</b> and <b>vpResample3D</b> provide a simpler (but less flexible) interface to <b>vpResample</b>. They take as arguments an input array with its dimensions, an output array with its dimensions, and a constant specifying a filter. The input array is resampled once for each dimension and then stored in the output array. These two routines automatically create a filter weight table and arrays for temporary results.</p>
<p>The remainder of this man page describe <b>vpResample</b>. The <i>vpc</i> argument is a VolPack context that contains a description of the resampling filter. Use <b>vpSetFilter</b> to define the filter. The volume data and rendering parameters currently stored in the context are not affected by calls to <b>vpResample</b>.</p>
<p>The remaining arguments to <b>vpResample</b> describe the size and layout of the input and output arrays. The two arrays must have the same number of dimensions, specified by <i>num_dimens.</i> The sizes of the dimensions are specified by <i>src_dimens</i> and <i>dst_dimens</i> which are 1D arrays with <i>num_dimens</i> elements in each array. <i>src_dimens[0]</i> is the size of the input dimension to be resampled. <i>dst_dimens[0]</i> is the size of the output dimension after resampling, so the scale factor is dst_dimens[0] / src_dimens[0]. The remaining elements of <i>src_dimens</i> give the sizes of the other input array dimensions in any order (although some orderings result in faster execution due to lower memory overhead). The other output array dimensions are ignored (although they should be the same as the corresponding input array dimensions since only one dimensions is resampled).</p>
<p>The <i>src_strides</i> and <i>dst_stride</i> arguments are 1D arrays that contain a stride in bytes for each dimension of the input and output arrays, stored in the same order as the dimensions sizes in <i>src_dimens</i>.</p>
<p>The <i>element_type</i> argument specifies the data type of each element of the input and output data arrays. The supported types are:</p>
<dl> 
<dt>VP_UCHAR</dt> 
<dd>Unsigned character (1 byte per element).</dd> 
<dt>VP_USHORT</dt> 
<dd>Unsigned short (2 bytes per element).</dd> 
<dt>VP_FLOAT</dt> 
<dd>Single-precision floating point (4 bytes per element).</dd>
</dl>
<p>Finally, the last two arguments to <b>vpResample</b> are pointers to the first elements of the input and output arrays.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_BAD_SIZE</dt> 
<dd>No filter weight table has been specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpsetfilter/">vpSetFilter</a>(3)</p>
