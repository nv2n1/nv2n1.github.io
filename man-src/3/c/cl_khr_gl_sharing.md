---
title: "cl_khr_gl_sharing(3)"
name: "cl_khr_gl_sharing"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_gl_sharing/"
description: "cl_khr_gl_sharing – Allow applications to use OpenGL buffer, texture and renderbuffer objects as OpenCL memory objects."
---

<p>cl_khr_gl_sharing – Allow applications to use OpenGL buffer, texture and renderbuffer objects as OpenCL memory objects.</p> <h3></h3>
<table> <tr> <td>cl_khr_gl_sharing</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>This is a Kronos-approved extension name. If this extension is supported, &quot;cl_khr_gl_sharing&quot; will be returned for <b>CL_DEVICE_EXTENSIONS</b> using <b>clGetDeviceInfo</b>(3clc).</p>
<p>The OpenCL specification in section 9.7 defines how to share data with texture and buffer objects in a parallel OpenGL implementation, but does not define how the association between an OpenCL context and an OpenGL context or share group is established. This extension defines optional attributes to OpenCL context creation routines which associate a GL context or share group object with a newly created OpenCL context. If this extension is supported by an implementation, the string <b>cl_khr_gl_sharing</b> will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc)</p>
<p>An OpenGL implementation supporting buffer objects and sharing of texture and buffer object images with OpenCL is required by this extension.</p>
<p>This section discusses OpenCL functions that allow applications to use OpenGL buffer, texture, and renderbuffer objects as OpenCL memory objects. This allows efficient sharing of data between OpenCL and OpenGL. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also OpenGL objects.</p>
<p>An OpenCL image object may be created from an OpenGL texture or renderbuffer object. An OpenCL buffer object may be created from an OpenGL buffer object.</p>
<p>OpenCL memory objects may be created from OpenGL objects if and only if the OpenCL context has been created from an OpenGL share group object or context. OpenGL share groups and contexts are created using platform specific APIs such as EGL, CGL, WGL, and GLX. On MacOS X, an OpenCL context may be created from an OpenGL share group object using the OpenCL platform extension cl_apple_gl_sharing. On other platforms including Microsoft Windows, Linux/Unix and others, an OpenCL context may be created from an OpenGL context using the Khronos platform extension <b>cl_khr_gl_sharing</b>. Refer to the platform documentation for your OpenCL implementation, or visit the Khronos Registry at http://www.khronos.org/registry/cl/ for more information.</p>
<p>Any supported OpenGL object defined within the GL share group object, or the share group associated with the GL context from which the CL context is created, may be shared, with the exception of the default OpenGL objects (i.e. objects named zero), which may not be shared.</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>GL internal format</b></td> <td style="text-align: center;"><b>CL image format (channel order, channel data type)</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA8</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT8 or CL_BGRA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA</b>, <b>GL_UNSIGNED_INT_8_8_8_8_REV</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_BGRA</b>, <b>GL_UNSIGNED_INT_8_8_8_8_REV</b></td> <td style="text-align: center;"><b>CL_BGRA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT16</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA8I, GL_RGBA8I_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_SIGNED_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16I, GL_RGBA16I_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_SIGNED_INT16</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA32I, GL_RGBA32I_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_SIGNED_INT32</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA8UI, GL_RGBA8UI_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNSIGNED_INT8</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16UI, GL_RGBA16UI_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNSIGNED_INT16</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA32UI, GL_RGBA32UI_EXT</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_UNSIGNED_INT32</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA16F, GL_RGBA16F_ARB</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_HALF_FLOAT</b></td> </tr> <tr> <td style="text-align: center;"><b>GL_RGBA32F, GL_RGBA32F_ARB</b></td> <td style="text-align: center;"><b>CL_RGBA, CL_FLOAT</b></td> </tr>
</table>

<p>Lifetime of Shared Objects</p>
<p>OpenCL Functions That Allow Sharing</p>
<p>Click an item in the table for details about that function.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>clGetGLContextInfoKHR</b>(3clc)</td> <td>Query the device.</td> </tr> <tr> <td><b>clCreateFromGLBuffer</b>(3clc)</td> <td>Creates an OpenCL buffer object from an OpenGL buffer object.</td> </tr> <tr> <td><b>clCreateFromGLTexture</b>(3clc)</td> <td>Creates an OpenCL image object, image array object, or image buffer object from an OpenGL texture object, texture array object, texture buffer object, or a single face of an OpenGL cubemap texture object.</td> </tr> <tr> <td><b>clCreateFromGLRenderbuffer</b>(3clc)</td> <td>Creates an OpenCL 2D image object from an OpenGL renderbuffer object.</td> </tr> <tr> <td><b>clGetGLObjectInfo</b>(3clc)</td> <td>Query an OpenGL memory object used to create an OpenCL memory object.</td> </tr> <tr> <td><b>clGetGLTextureInfo</b>(3clc)</td> <td>Get additional information about the GL texture object associated with a memory object.</td> </tr> <tr> <td><b>clEnqueueAcquireGLObjects</b>(3clc)</td> <td>Acquire OpenCL memory objects that have been created from OpenGL objects.</td> </tr> <tr> <td><b>clEnqueueReleaseGLObjects</b>(3clc)</td> <td>Release OpenCL memory objects that have been created from OpenGL objects.</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>clGetGLContextInfoKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 39, section 9.6 - Creating CL context from a GL context or share group</p>
