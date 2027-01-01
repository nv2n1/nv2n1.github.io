---
title: "write_image1d(3)"
name: "write_image1d"
section: "3"
letter: "w"
url: "/docs/linux/man/3-write_image1d/"
description: "write_image1d – Write color value to location in a 1D image object."
---

<p>write_image1d – Write color value to location in a 1D image object.</p> <h2></h2>
<p><b>void write_imagef(image1d_t </b><i>image</i><b>, int </b><i>coord</i><b>, float4 </b><i>color</i><b>);</b></p>
<p><b>void write_imagef(image1d_buffer_t </b><i>image</i><b>, int </b><i>coord</i><b>, float4 </b><i>color</i><b>);</b></p>
<p><b>void write_imagef(image1d_array_t </b><i>image</i><b>, int2 </b><i>coord</i><b>, float4 </b><i>color</i><b>);</b></p>
<p><b>void write_imagei(image1d_t </b><i>image</i><b>, int </b><i>coord</i><b>, int4 </b><i>color</i><b>);</b></p>
<p><b>void write_imagei(image1d_buffer_t </b><i>image</i><b>, int </b><i>coord</i><b>, int4 </b><i>color</i><b>);</b></p>
<p><b>void write_imagei(image1d_array_t </b><i>image</i><b>, int2 </b><i>coord</i><b>, int4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageui(image1d_t </b><i>image</i><b>, int </b><i>coord</i><b>, uint4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageui(image1d_buffer_t </b><i>image</i><b>, int </b><i>coord</i><b>, uint4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageui(image1d_array_t </b><i>image</i><b>, int2 </b><i>coord</i><b>, uint4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageh(image1d_t </b><i>image</i><b>, int </b><i>coord</i><b>, half4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageh(image1d_buffer_t </b><i>image</i><b>, int </b><i>coord</i><b>, half4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageh(image1d_array_t </b><i>image</i><b>, int2 </b><i>coord</i><b>, half4 </b><i>color</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p><b>write_imagef</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the pre-defined packed formats or set to <b>CL_SNORM_INT8</b>, <b>CL_UNORM_INT8</b>, <b>CL_SNORM_INT16</b>, <b>CL_UNORM_INT16</b>, <b>CL_HALF_FLOAT</b>, or <b>CL_FLOAT</b>. Appropriate data format conversion will be done to convert channel data from a floating-point value to actual data format in which the channels are stored.</p>
<p><b>write_imagei</b> functions can only be used with image objects created with <i>image_channel_data_type</i> set to one of the following values: <b>CL_SIGNED_INT8</b>, <b>CL_SIGNED_INT16</b>, or <b>CL_SIGNED_INT32</b>.</p>
<p><b>write_imageui</b> functions can only be used with image objects created with <i>image_channel_data_type</i> set to one of the following values: <b>CL_UNSIGNED_INT8</b>, <b>CL_UNSIGNED_INT16</b>, or <b>CL_UNSIGNED_INT32</b>.</p>
<p>The <b>write_imageh</b> functions are enabled when the half type is supported and can only be used with image objects created with <i>image_channel_data_type</i> set to one of the pre-defined packed formats or set to <b>CL_SNORM_INT8</b>, <b>CL_UNORM_INT8</b>, <b>CL_SNORM_INT16</b>, <b>CL_UNORM_INT16</b> or <b>CL_HALF_FLOAT</b>. Appropriate data format conversion will be done to convert channel data from a floating-point value to actual data format in which the channels are stored. Functions that take image1d_t or image1d_buffer_t.PP The functions that take image1d_t or image1d_buffer_t write the <i>color</i> value to the location specified by <i>coord</i> in the 1D image or 1D image buffer object specified by <i>image</i>. Appropriate data format conversion to the specified image format is done before writing the color value. <i>coord</i> is considered to be unnormalized coordinates and must be in the range 0... image width - 1.</p>
<p>for functions taking image1d_t or image1d_buffer_t, the behavior of <b>write_imagef</b>, <b>write_imagei</b>, <b>write_imageui</b>, and <b>write_imageh</b> for image objects created with <i>image_channel_data_type</i> values not specified in the description above or with coordinate values that are not in the range (0... image width - 1), is undefined. Functions that take image1d_array_t.PP The functions that take image1d_array_t write the <i>color</i> value to the location specified by <i>coord.x</i> in the 1D image identified by <i>coord.y</i> in the 1D image array specified by <i>image</i>. Appropriate data format conversion to the specified image format is done before writing the color value. <i>coord.x</i> and <i>coord.y</i> are considered to be unnormalized coordinates and must be in the range 0 ... image width - 1 and 0 ... image number of layers - 1.</p>
<p>For functions taking image1d_array_t, the behavior of <b>write_imagef</b>, <b>write_imagei</b> and <b>write_imageui</b> for image objects created with <i>image_channel_data_type</i> values not specified in the description above or with (x, y) coordinate values that are not in the range (0 ... image width - 1, 0 ...image number of layers - 1), respectively, is undefined.</p> <h2>NOTES</h2>
<p>The built-in functions defined in this section can only be used with image memory objects. An image memory object can be accessed by specific function calls that read from and/or write to specific locations in the image.</p>
<p>Image memory objects that are being read by a kernel should be declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier. <b>write_image</b> calls to image memory objects declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier will generate a compilation error. Image memory objects that are being written to by a kernel should be declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier. <b>read_image</b> calls to image memory objects declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier will generate a compilation error. <b>read_image</b> and <b>write_image</b> calls to the same image memory object in a kernel are not supported.</p>
<p>The <b>read_image</b> calls returns a four component floating-point, integer or unsigned integer color value. The color values returned by <b>read_image</b> are identified as x, y, z, w where x refers to the red component, y refers to the green component, z refers to the blue component and w refers to the alpha component.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>imageFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 292, section 6.12.14 - Image Read and Write Functions</p>
