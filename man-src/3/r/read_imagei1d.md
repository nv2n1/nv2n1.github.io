---
title: "read_imagei1d(3)"
name: "read_imagei1d"
section: "3"
letter: "r"
url: "/docs/linux/man/3-read_imagei1d/"
description: "read_image{i|ui}_(1D) – Do an element lookup in the 1D image object, returning unnormalized signed integer and unsigned integer values."
---

<p>read_image{i|ui}_(1D) – Do an element lookup in the 1D image object, returning unnormalized signed integer and unsigned integer values.</p> <h2></h2>
<p><b>int4 read_imagei(image1d_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, int </b><i>coord</i><b>);</b></p>
<p><b>int4 read_imagei(image1d_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, float </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, int </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, float </b><i>coord</i><b>);</b></p>
<p><b>int4 read_imagei(image1d_t </b><i>image</i><b>, int </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_t </b><i>image</i><b>, int </b><i>coord</i><b>);</b></p>
<p><b>int4 read_imagei(image1d_buffer_t </b><i>image</i><b>, int </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_buffer_t </b><i>image</i><b>, int </b><i>coord</i><b>);</b></p>
<p><b>int4 read_imagei(image1d_array_t </b><i>image</i><b>, int2 </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_array_t </b><i>image</i><b>, int2 </b><i>coord</i><b>);</b></p>
<p><b>int4 read_imagei(image1d_array_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, int2 </b><i>coord</i><b>);</b></p>
<p><b>int4 read_imagei(image1d_array_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, float2 </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_array_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, int2 </b><i>coord</i><b>);</b></p>
<p><b>uint4 read_imageui(image1d_array_t </b><i>image</i><b>, sampler_t </b><i>sampler</i><b>, float2 </b><i>coord</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>For the forms that take an <b>image1d_t</b>, use the coordinate <i>(coord.x, coord.y)</i> to do an element lookup in the 2D image object specified by <i>image</i>.</p>
<p>For the forms that take an <b>image1d_array_t</b>, use <i>coord.x</i> to do an element lookup in the 1D image identified by <i>coord.y</i> in the 1D image array specified by <i>image</i>.</p>
<p>The samplerless read image functions behave exactly as the corresponding read image functions that take integer coordinates and a sampler with filter mode set to <b>CLK_FILTER_NEAREST</b>, normalized coordinates set to <b>CLK_NORMALIZED_COORDS_FALSE</b> and addressing mode to <b>CLK_ADDRESS_NONE</b>.</p>
<p><b>read_imagei</b> and <b>read_imageui</b> return unnormalized signed integer and unsigned integer values respectively. Each channel will be stored in a 32-bit integer.</p>
<p><b>read_imagei</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the following values: <b>CL_SIGNED_INT8</b>, <b>CL_SIGNED_INT16</b>, or <b>CL_SIGNED_INT32</b>. If the <i>image_channel_data_type</i> is not one of the above values, the values returned by <b>read_imagei</b> are undefined.</p>
<p><b>read_imageui</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the following values: <b>CL_UNSIGNED_INT8</b>, <b>CL_UNSIGNED_INT16</b>, and <b>CL_UNSIGNED_INT32</b>. If the <i>image_channel_data_type</i> is not one of the above values, the values returned by <b>read_imageui</b> are undefined.</p>
<p>The <b>read_imagei</b> and <b>read_imageui</b> calls support a nearest filter only. The <i>filter_mode</i> specified in <i>sampler</i> must be set to <b>CLK_FILTER_NEAREST</b>; otherwise the values returned are undefined.</p>
<p>Furthermore, the <b>read_imagei</b> returned are undefined. and <b>read_imageui</b> calls that take integer coordinates must use a returned are undefined. sampler with normalized coordinates set to <b>CLK_NORMALIZED_COORDS_FALSE</b> and addressing returned are undefined. mode set to <b>CLK_ADDRESS_CLAMP_TO_EDGE</b>, <b>CLK_ADDRESS_CLAMP</b> or <b>CLK_ADDRESS_NONE</b>; otherwise returned are undefined. the values returned are undefined. returned are undefined.</p> <h2>NOTES</h2>
<p>The built-in functions defined in this section can only be used with image memory objects. An image memory object can be accessed by specific function calls that read from and/or write to specific locations in the image.</p>
<p>Image memory objects that are being read by a kernel should be declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier. <b>write_image</b> calls to image memory objects declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier will generate a compilation error. Image memory objects that are being written to by a kernel should be declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier. <b>read_image</b> calls to image memory objects declared with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) qualifier will generate a compilation error. <b>read_image</b> and <b>write_image</b> calls to the same image memory object in a kernel are not supported.</p>
<p>The <b>read_image</b> calls returns a four component floating-point, integer or unsigned integer color value. The color values returned by <b>read_image</b> are identified as x, y, z, w where x refers to the red component, y refers to the green component, z refers to the blue component and w refers to the alpha component.</p>
<p>The following table describes the mapping of the number of channels of an image element to the appropriate components in the <b>float4</b>, <b>int4</b> or <b>uint4</b> vector data type for the color values returned by <b>read_image{f|i|ui}</b> or supplied to <b>write_image{f|i|ui}</b>. The unmapped components will be set to <b>0.0</b> for red, green and blue channels and will be set to <b>1.0</b> for the alpha channel.</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Channel Order</b></td> <td style="text-align: center;"><b></b><b>float4</b>, <b>int4</b> or <b>uint4</b> components of channel data</td> </tr> <tr> <td style="text-align: center;"><b>CL_R</b>, <b>CL_Rx</b></td> <td style="text-align: center;"><b>(r, 0.0, 0.0, 1.0)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_A</b></td> <td style="text-align: center;"><b>(0.0, 0.0, 0.0, a)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RG</b>, <b>CL_RGx</b></td> <td style="text-align: center;"><b>(r, g, 0.0, 1.0)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RA</b></td> <td style="text-align: center;"><b>(r, 0.0, 0.0, a)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RGB</b>, <b>CL_RGBx</b></td> <td style="text-align: center;"><b>(r, g, b, 1.0)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RGBA, CL_BGRA, CL_ARGB</b></td> <td style="text-align: center;"><b>(r, g, b, a)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_INTENSITY</b></td> <td style="text-align: center;"><b>(I, I, I, I)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_LUMINANCE</b></td> <td style="text-align: center;"><b>(L, L, L, 1.0)</b></td> </tr>
</table>

<p>A kernel that uses a sampler with the <b>CL_ADDRESS_CLAMP</b> addressing mode with multiple images may result in additional samplers being used internally by an implementation. If the same sampler is used with multiple images called via <b>read_image{f|i|ui}</b>, then it is possible that an implementation may need to allocate an additional sampler to handle the different border color values that may be needed depending on the image formats being used. These implementation allocated samplers will count against the maximum sampler values supported by the device and given by <b>CL_DEVICE_MAX_SAMPLERS</b>. Enqueuing a kernel that requires more samplers than the implementation can support will result in a <b>CL_OUT_OF_RESOURCES</b> error being returned.</p> <h2>SPECIFICATION</h2>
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
