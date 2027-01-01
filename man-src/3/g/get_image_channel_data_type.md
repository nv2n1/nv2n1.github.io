---
title: "get_image_channel_data_type(3)"
name: "get_image_channel_data_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_image_channel_data_type/"
description: "get_image_channel_data_type – Return the channel data type."
---

<p>get_image_channel_data_type – Return the channel data type.</p> <h2></h2>
<p><b>int get_image_channel_data_type(image1d_t </b><i>image</i><b>);</b></p>
<p><b>int get_image_channel_data_type(image1d_buffer_t </b><i>image</i><b>);</b></p>
<p><b>int get_image_channel_data_type(image2d_t </b><i>image</i><b>);</b></p>
<p><b>int get_image_channel_data_type(image3d_t </b><i>image</i><b>);</b></p>
<p><b>int get_image_channel_data_type(image1d_array_t </b><i>image</i><b>);</b></p>
<p><b>int get_image_channel_data_type(image2d_array_t </b><i>image</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Return the channel data type. Valid values are:</p>
 <pre>CLK_SNORM_INT8
CLK_SNORM_INT16
CLK_UNORM_INT8
CLK_UNORM_INT16
CLK_UNORM_SHORT_565
CLK_UNORM_SHORT_555
CLK_UNORM_SHORT_101010
CLK_SIGNED_INT8
CLK_SIGNED_INT16
CLK_SIGNED_INT32
CLK_UNSIGNED_INT8
CLK_UNSIGNED_INT16
CLK_UNSIGNED_INT32
CLK_HALF_FLOAT
CLK_FLOAT</pre>  <h2>NOTES</h2>
<p>The values returned by <b>get_image_channel_order</b> as shown above with the <b>CLK_</b> prefixes correspond to the <b>CL_</b> prefixes used to describe the image channel order and data type in the table of supported names and values in <b><a href="/docs/linux/man/3-clcreatesubbuffer/">clCreateSubBuffer</a></b>(3clc) and list of supported Image Channel Order Values for <b><a href="/docs/linux/man/3-clcreateimage/">clCreateImage</a></b>(3clc). For example, both <b>CL_UNORM_INT8</b> and <b>CLK_UNORM_INT8</b> refer to an image channel data type that is an unnormalized unsigned 8-bit integer.</p>
<p>The following table describes the mapping of the number of channels of an image element to the appropriate components in the float4, int4 or uint4 vector data type for the color values returned by <b>read_image{f|i|ui}</b> or supplied to <b>write_image{f|i|ui}</b>. The unmapped components will be set to <b>0.0</b> for red, green and blue channels and will be set to <b>1.0</b> for the alpha channel.</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Channel Order</b></td> <td style="text-align: center;"><b></b><b>float4</b>, <b>int4</b> or <b>unsigned int4</b> components of channel data</td> </tr> <tr> <td style="text-align: center;"><b>CL_R</b>, <b>CL_Rx</b></td> <td style="text-align: center;"><b>(r, 0.0, 0.0, 1.0)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_A</b></td> <td style="text-align: center;"><b>(0.0, 0.0, 0.0, a)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RG</b>, <b>CL_RGx</b></td> <td style="text-align: center;"><b>(r, g, 0.0, 1.0)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RA</b></td> <td style="text-align: center;"><b>(r, 0.0, 0.0, a)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RGB</b>, <b>CL_RGBx</b></td> <td style="text-align: center;"><b>(r, g, b, 1.0)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_RGBA, CL_BGRA, CL_ARGB</b></td> <td style="text-align: center;"><b>(r, g, b, a)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_INTENSITY</b></td> <td style="text-align: center;"><b>(I, I, I, I)</b></td> </tr> <tr> <td style="text-align: center;"><b>CL_LUMINANCE</b></td> <td style="text-align: center;"><b>(L, L, L, 1.0)</b></td> </tr>
</table>

<p>A kernel that uses a sampler with the <b>CL_ADDRESS_CLAMP</b> addressing mode with multiple images may result in additional samplers being used internally by an implementation. If the same sampler is used with multiple images called via <b>read_imagef2d</b>(3clc), then it is possible that an implementation may need to allocate an additional sampler to handle the different border color values that may be needed depending on the image formats being used. These implementation allocated samplers will count against the maximum sampler values supported by the device and given by <b>CL_DEVICE_MAX_SAMPLERS</b>. Enqueuing a kernel that requires more samplers than the implementation can support will result in a <b>CL_OUT_OF_RESOURCES</b> error being returned.</p> <h2>SPECIFICATION</h2>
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
