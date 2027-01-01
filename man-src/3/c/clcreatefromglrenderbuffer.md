---
title: "clCreateFromGLRenderbuffer(3)"
name: "clcreatefromglrenderbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatefromglrenderbuffer/"
description: "clCreateFromGLRenderbuffer – Creates an OpenCL 2D image object from an OpenGL renderbuffer object."
---

<p>clCreateFromGLRenderbuffer – Creates an OpenCL 2D image object from an OpenGL renderbuffer object.</p> <h2></h2>
<p><b>cl_mem clCreateFromGLRenderbuffer(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, GLuint </b><i>renderbuffer</i><b>, cl_int *</b><i> errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>A valid OpenCL context created from an OpenGL context.</p>
<p><i> flags </i></p>
<p>A bit-field that is used to specify usage information. Refer to the table at <b>clCreateBuffer</b>(3clc) for a description of <i>flags</i>. Only <b>CL_MEM_READ_ONLY</b>, <b>CL_MEM_WRITE_ONLY</b>, and <b>CL_MEM_READ_WRITE</b> values specified in the table at <b>clCreateBuffer</b>(3clc) can be used.</p>
<p><i> renderbuffer </i></p>
<p>The name of a GL renderbuffer object. The renderbuffer storage must be specified before the image object can be created. The <i>renderbuffer</i> format and dimensions defined by OpenGL will be used to create the 2D image object. Only GL renderbuffers with internal formats that map to appropriate image channel order and data type specified in the table of supported Image Channel Order Values and the table of supported Image Channel Data Types for <b></b><b>cl_image_format</b>(3clc) can be used to create the 2D image object.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code as described below. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>DESCRIPTION</h2>
<p>If the state of a GL renderbuffer object is modified through the GL API (i.e. changes to the dimensions or format used to represent pixels of the GL renderbuffer using appropriate GL API calls such as <b>glRenderbufferStorage</b>) while there exists a corresponding CL image object, subsequent use of the CL image object will result in undefined behavior.</p>
<p>The <b>clRetainMemObject</b>(3clc) and <b>clReleaseMemObject</b>(3clc) functions can be used to retain and release the image objects.</p>
<p>The table below (Table 9.4) describes the list of GL texture internal formats and the corresponding CL image formats. If a GL texture object with an internal format from the table below is successfully created by OpenGL, then there is guaranteed to be a mapping to one of the corresponding CL image format(s) in that table. Texture objects created with other OpenGL internal formats may (but are not guaranteed to) have a mapping to a CL image format; if such mappings exist, they are guaranteed to preserve all color components, data types, and at least the number of bits/component actually allocated by OpenGL for that format.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>GL internal format</b></td> <td style="text-align: center;"><b>CL image format (channel order, channel data type)</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA8</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT8 or CL_BGRA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA</b>, <b>GL_UNSIGNED_INT_8_8_8_8_REV</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_BGRA</b>, <b>GL_UNSIGNED_INT_8_8_8_8_REV</b></td> <td style="text-align: center;"><b>CL_BGRA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT16</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA8I, GL_RGBA8I_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_SIGNED_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16I, GL_RGBA16I_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_SIGNED_INT16</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA32I, GL_RGBA32I_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_SIGNED_INT32</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA8UI, GL_RGBA8UI_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNSIGNED_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16UI, GL_RGBA16UI_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNSIGNED_INT16</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA32UI, GL_RGBA32UI_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNSIGNED_INT32</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16F, GL_RGBA16F_ARB</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_HALF_FLOAT</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA32F, GL_RGBA32F_ARB</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_FLOAT</b></td> </tr>
</table>
 <h2>ERRORS</h2>
<p>Returns a valid non-zero OpenCL image object and <i>errcode_ret</i> is set to CL_SUCCESS if the image object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context or was not created from a GL context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid.</p>

<p>•CL_INVALID_GL_OBJECT if <i>renderbuffer</i> is not a GL renderbuffer object or if the width or height of <i>renderbuffer</i> is zero.</p>

<p>•CL_INVALID_IMAGE_FORMAT_DESCRIPTOR if the OpenGL renderbuffer internal format does not map to a supported OpenCL image format.</p>

<p>•CL_INVALID_OPERATION if <i>renderbuffer</i> is a multi-sample GL renderbuffer object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_gl_sharing</b>(3clc), <b>clCreateBuffer</b>(3clc), <b>cl_image_format</b>(3clc), <b>clRetainMemObject</b>(3clc), <b>clReleaseMemObject</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 53, section 9.7.4 - CL Image Objects -&gt; GL Renderbuffers</p>
