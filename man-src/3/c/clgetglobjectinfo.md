---
title: "clGetGLObjectInfo(3)"
name: "clgetglobjectinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetglobjectinfo/"
description: "clGetGLObjectInfo – Query an OpenGL memory object used to create an OpenCL memory object."
---

<p>clGetGLObjectInfo – Query an OpenGL memory object used to create an OpenCL memory object.</p> <h2></h2>
<p><b>cl_int clGetGLObjectInfo(cl_mem </b><i>memobj</i><b>, cl_gl_object_type *</b><i>gl_object_type</i><b>, GLuint *</b><i>gl_object_name</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>gl_object_type </i></p>
<p>Returns the type of GL object attached to <i>memobj</i> and can be <b>CL_GL_OBJECT_BUFFER</b>, <b>CL_GL_OBJECT_TEXTURE2D</b>, <b>CL_GL_OBJECT_TEXTURE3D</b>, <b>CL_GL_OBJECT_TEXTURE2D_ARRAY</b>, <b>CL_GL_OBJECT_TEXTURE1D</b>, <b>CL_GL_OBJECT_TEXTURE1D_ARRAY</b>, <b>CL_GL_OBJECT_TEXTURE_BUFFER</b>, or <b>CL_GL_OBJECT_RENDERBUFFER</b>. If <i>gl_object_type</i> is NULL, it is ignored.</p>
<p><i> gl_object_name </i></p>
<p>Returns the GL object name used to create <i>memobj</i>. If <i>gl_object_name</i> is NULL, it is ignored.</p> <h2>DESCRIPTION</h2>
<p>The OpenGL object used to create the OpenCL memory object and information about the object type i.e. whether it is a texture, renderbuffer, or buffer object can be queried using this function.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the call was executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_MEM_OBJECT if <i>memobj</i> is not a valid OpenCL memory object.</p>

<p>•CL_INVALID_GL_OBJECT if there is no GL object associated with <i>memobj</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_gl_sharing</b>(3clc), <b>clGetGLTextureInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 54, section 9.7.5 - Querying GL object information from a CL...</p>
