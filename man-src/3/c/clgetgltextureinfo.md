---
title: "clGetGLTextureInfo(3)"
name: "clgetgltextureinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetgltextureinfo/"
description: "clGetGLTextureInfo – Returns additional information about the GL texture object associated with a memory object."
---

<p>clGetGLTextureInfo – Returns additional information about the GL texture object associated with a memory object.</p> <h2></h2>
<p><b>cl_int clGetGLTextureInfo(cl_mem </b><i>memobj</i><b>, cl_gl_texture_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> param_name </i></p>
<p>Specifies what additional information about the GL texture object associated with <i>memobj</i> to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetGLTextureInfo</b> is described in the table below.</p>
<p><i> param_value </i></p>
<p>A pointer to memory where the result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> </i><i></i><i> param_value_size </i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table below.</p>
<p><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_gl_texture_info</b></td> <td><b>Return Type</b></td> <td><b>Information returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_GL_TEXTURE_TARGET</b></td> <td>GLenum</td> <td>The <i>texture_target</i> argument specified in <b>clCreateFromGLTexture</b>(3clc).</td> </tr> <tr> <td><b>CL_GL_MIPMAP_LEVEL</b></td> <td>GLint</td> <td>The <i>miplevel</i> argument specified in <b>clCreateFromGLTexture</b>(3clc).</td> </tr>
</table>
 <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_MEM_OBJECT if <i>memobj</i> is not a valid OpenCL memory object</p>

<p>•CL_INVALID_GL_OBJECT if there is no GL texture object associated with <i>memobj</i>.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL, or if <i>param_value</i> and <i>param_value_size_ret</i> are NULL.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_gl_sharing</b>(3clc), <b>clGetGLObjectInfo</b>(3clc), <b>clCreateFromGLTexture</b>(3clc), <b>clCreateFromGLTexture</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 55, section 9.7.5 - Querying GL object information from a CL...</p>
