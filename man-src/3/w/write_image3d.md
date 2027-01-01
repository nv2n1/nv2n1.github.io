---
title: "write_image3d(3)"
name: "write_image3d"
section: "3"
letter: "w"
url: "/docs/linux/man/3-write_image3d/"
description: "write_image – Write color value to location in a 3D image object."
---

<p>write_image – Write color value to location in a 3D image object.</p> <h2></h2>
<p><b>void write_imagef(image3d_t </b><i>image</i><b>, int4 </b><i>coord</i><b>, float4 </b><i>color</i><b>);</b></p>
<p><b>void write_imagei(image3d_t </b><i>image</i><b>, int4 </b><i>coord</i><b>, int4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageui(image3d_t </b><i>image</i><b>, int4 </b><i>coord</i><b>, uint4 </b><i>color</i><b>);</b></p>
<p><b>void write_imageh(image3d_t </b><i>image</i><b>, int4 </b><i>coord</i><b>, half4 </b><i>color</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Writes to a 3D image memory object are only supported when the <b><a href="/docs/linux/man/3-cl_khr_3d_image_writes/">cl_khr_3d_image_writes</a></b>(3clc) extension is implemented. Reads and writes to the same 3D image memory object are not allowed in a kernel.</p>
<p>An application that wants to use this extension to write to 3D image memory objects will need to include the #pragma OPENCL EXTENSION <b><a href="/docs/linux/man/3-cl_khr_3d_image_writes/">cl_khr_3d_image_writes</a></b>(3clc) : enable directive in the OpenCL program source.</p>
<p>These functions write <i>color</i> value to location specified by coordinate <i>(x, y, z)</i> in the 3D image object specified by <i>image</i>. Appropriate data format conversion to the specified image format is done before writing the color value. <i>coord.x</i>, <i>coord.y</i> and <i>coord.z</i> are considered to be unnormalized coordinates and must be in the range 0 ... image width - 1, 0 ... image height - 1 and 0 ... image depth - 1.</p>
<p><b>write_imagef</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the pre-defined packed formats or set to <b>CL_SNORM_INT8</b>, <b>CL_UNORM_INT8</b>, <b>CL_SNORM_INT16</b>, <b>CL_UNORM_INT16</b>, <b>CL_HALF_FLOAT</b> or <b>CL_FLOAT</b>. Appropriate data format conversion will be done to convert channel data from a floating-point value to actual data format in which the channels are stored.</p>
<p><b>write_imagei</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the following values: <b>CL_SIGNED_INT8</b>, <b>CL_SIGNED_INT16</b>, or <b>CL_SIGNED_INT32</b>.</p>
<p><b>write_imageui</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the following values: <b>CL_UNSIGNED_INT8</b>, <b>CL_UNSIGNED_INT16</b>, or <b>CL_UNSIGNED_INT32</b>.</p>
<p>The behavior of <b>write_imagef</b>, <b>write_imagei</b> and <b>write_imageui</b> for image objects with <i>image_channel_data_type</i> values not specified in the description above or with <i>(x, y, z)</i> coordinate values that are not in the range (0 ... image width - 1, 0 ... image height - 1, 0 ... image depth - 1), respectively, is undefined.</p>
<p><b>write_imageh</b> can only be used with image objects created with <i>image_channel_data_type</i> set to one of the pre-defined packed formats or set to <b>CL_SNORM_INT8</b>, <b>CL_UNORM_INT8</b>, <b>CL_SNORM_INT16</b>, <b>CL_UNORM_INT16</b> or <b>CL_HALF_FLOAT</b>.</p>
<p>The behavior of <b>write_imageh</b> for image objects created with <i>image_channel_data_type</i> values not specified in the description above or with <i>(x, y, z)</i> coordinate values that are not in the range (0 ... image width - 1, 0 ... image height - 1, 0 ... image depth - 1), respectively, is undefined.</p>
<p>An application that wants to use <b>half</b> and <b>half</b><b></b><i>n</i> types will need to include the #pragma OPENCL EXTENSION cl_khr_fp16 : enable directive.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>imageFunctions</b>(3clc), <b><a href="/docs/linux/man/3-cl_khr_3d_image_writes/">cl_khr_3d_image_writes</a></b>(3clc) <b>scalarDataTypes</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 12, section 9.4 - Writing to 3D image memory objects</p>
