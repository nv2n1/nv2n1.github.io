---
title: "clCreateFromGLTexture(3)"
name: "clcreatefromgltexture"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatefromgltexture/"
description: "clCreateFromGLTexture – Creates an OpenCL image object, image array object, or image buffer object from an OpenGL texture object, texture array object, texture buffer object, or a single face of an OpenGL cubemap..."
---

<p>clCreateFromGLTexture – Creates an OpenCL image object, image array object, or image buffer object from an OpenGL texture object, texture array object, texture buffer object, or a single face of an OpenGL cubemap texture object.</p> <h2></h2>
<p><b>cl_mem clCreateFromGLTexture(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, GLenum </b><i>texture_target</i><b>, GLint </b><i>miplevel</i><b>, GLuint </b><i>texture</i><b>, cl_int *</b><i> errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>A valid OpenCL context created from an OpenGL context.</p>
<p><i> flags </i></p>
<p>A bit-field that is used to specify usage information. Refer to the table for <b></b><b>clCreateBuffer</b>(3clc)for a description of <i>flags</i>. Only the values <b>CL_MEM_READ_ONLY</b>, <b>CL_MEM_WRITE_ONLY</b> and <b>CL_MEM_READ_WRITE</b> can be used.</p>
<p><i> texture_target </i></p> <p><i>texture_target</i> This value must be one of <b>GL_TEXTURE_1D</b>, <b>GL_TEXTURE_1D_ARRAY</b>, <b>GL_TEXTURE_BUFFER</b>, <b>GL_TEXTURE_2D</b>, <b>GL_TEXTURE_2D_ARRAY</b>, <b>GL_TEXTURE_3D</b>, <b>GL_TEXTURE_CUBE_MAP_POSITIVE_X</b>, <b>GL_TEXTURE_CUBE_MAP_POSITIVE_Y</b>, <b>GL_TEXTURE_CUBE_MAP_POSITIVE_Z</b>, <b>GL_TEXTURE_CUBE_MAP_NEGATIVE_X</b>, <b>GL_TEXTURE_CUBE_MAP_NEGATIVE_Y</b>, <b>GL_TEXTURE_CUBE_MAP_NEGATIVE_Z</b>, or <b>GL_TEXTURE_RECTANGLE</b>. This requires OpenGL 3.1. Alternatively, <b>GL_TEXTURE_RECTANGLE_ARB</b> may be specified if the OpenGL extension GL_ARB_texture_rectangle is supported. <i>texture_target</i> is used only to define the image type of <i>texture</i>. No reference to a bound GL texture object is made or implied by this parameter.</p> <p><i> miplevel </i></p>
<p>The mipmap level to be used. If <i>texture_target</i> is <b>GL_TEXTURE_BUFFER</b>, miplevel must be 0. Implementations may return <b>CL_INVALID_OPERATION</b> for miplevel values &gt; 0</p>
<p><i> texture </i></p>
<p>The name of a GL 1D, 2D, 3D, 1D array, 2D array, cubemap, rectangle or buffer texture object. The texture object must be a complete texture as per OpenGL rules on texture completeness. The <i>texture</i> format and dimensions defined by OpenGL for the specified <i>miplevel</i> of the texture will be used to create the OpenCL image memory object. Only GL texture objects with an internal format that maps to appropriate image channel order and data type specified in tables 5.5 and 5.6 may be used to create the OpenCL image memory object.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code as described below. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>If the state of a GL texture object is modified through the GL API (e.g. <b>glTexImage2D</b>, <b>glTexImage3D</b> or the values of the texture parameters <b>GL_TEXTURE_BASE_LEVEL</b> or <b>GL_TEXTURE_MAX_LEVEL</b> are modified) while there exists a corresponding CL image object, subsequent use of the CL image object will result in undefined behavior.</p>
<p>The <b>clRetainMemObject</b>(3clc) and <b>clReleaseMemObject</b>(3clc) functions can be used to retain and release the image objects.</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero OpenCL image object and <i>errcode_ret</i> is set to CL_SUCCESS if the image object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context or was not created from a GL context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid or if value specified in <i>texture_target</i> is not one of the values specified in the description of <i>texture_target</i>.</p>

<p>•CL_INVALID_MIP_LEVEL if <i>miplevel</i> is less than the value of <i>level</i><i>base</i> (for OpenGL implementations) or zero (for OpenGL ES implementations); or greater than the value of <i>q</i> (for both OpenGL and OpenGL ES). <i>level</i><i>base</i> and <i>q</i> are defined for the texture in section 3.8.10 (Texture Completeness) of the OpenGL 2.1 specification and section 3.7.10 of the OpenGL ES 2.0.</p>

<p>•CL_INVALID_MIP_LEVEL if <i>miplevel</i> is greater than zero and the OpenGL implementation does not support creating from non-zero mipmap levels.</p>

<p>•CL_INVALID_GL_OBJECT if <i>texture</i> is not a GL texture object whose type matches <i>texture_target</i>, if the specified <i>miplevel</i> of <i>texture</i> is not defined, or if the width or height of the specified <i>miplevel</i> is zero.</p>

<p>•CL_INVALID_IMAGE_FORMAT_DESCRIPTOR if the OpenGL texture internal format does not map to a supported OpenCL image format.</p>

<p>•CL_INVALID_OPERATION if texture is a GL texture object created with a border width value greater than zero.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p>obsolete page replaced by clCreateFromGLTexture</p>
<p><b>cl_khr_gl_sharing</b>(3clc), <b>clCreateBuffer</b>(3clc), <b>clCreateFromGLTexture</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 50, section 9.7.3 - CL Image Objects -&gt; GL Textures</p>
