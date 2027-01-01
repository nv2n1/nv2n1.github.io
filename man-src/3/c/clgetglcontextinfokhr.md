---
title: "clGetGLContextInfoKHR(3)"
name: "clgetglcontextinfokhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetglcontextinfokhr/"
description: "clGetGLContextInfoKHR – Get OpenGL context information."
---

<p>clGetGLContextInfoKHR – Get OpenGL context information.</p> <h2></h2>
<p><b>cl_int clGetGLContextInfoKHR(const cl_context_properties *</b><i>properties</i><b>, cl_gl_context_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>properties</i></p>
<p>Points to an attribute list whose format and valid contents are identical to the <i>properties</i> argument of <b>clCreateContext</b>(3clc). <i>properties</i> must identify a single valid GL context or GL share group object.</p>
<p><i>param_name</i></p>
<p>A constant that specifies the GL context information to query, and must be one of the values shown in the table below.</p>
<p><i>param_value_size</i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be greater than or equal to the size of the return type described in the table below.</p>
<p><i>param_value</i></p>
<p>A pointer to memory where the result of the query is returned as described in the table below. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value_size_ret</i></p>
<p>Returns the actual size in bytes of data being queried by <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>param_name</b></td> <td><b>Return Type</b></td> <td><b>Information returned in param_value</b></td> </tr> <tr> <td><b>CL_CURRENT_DEVICE_FOR_GL_CONTEXT_KHR</b></td> <td>cl_device_id</td> <td>Return the CL device currently associated with the specified OpenGL context.</td> </tr> <tr> <td><b>CL_DEVICES_FOR_GL_CONTEXT_KHR</b></td> <td>cl_device_id[]</td> <td>List of all CL devices which may be associated with the specified OpenGL context.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The OpenGL object used to create the OpenCL memory object and information about the object type i.e. whether it is a texture, renderbuffer, or buffer object can be queried using this function.</p> <h2>NOTES</h2>
<p>The OpenCL specification in section 9.7 defines how to share data with texture and buffer objects in a parallel OpenGL implementation, but does not define how the association between an OpenCL context and an OpenGL context or share group is established. This extension defines optional attributes to OpenCL context creation routines which associate a GL context or share group object with a newly created OpenCL context. If this extension is supported by an implementation, the string &quot;cl_khr_gl_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>An OpenGL implementation supporting buffer objects and sharing of texture and buffer object images with OpenCL is required by this extension.</p>
<p>OpenCL device(s) corresponding to an OpenGL context may be queried. Such a device may not always exist (for example, if an OpenGL context is specified on a GPU not supporting OpenCL command queues, but which does support shared CL/GL objects), and if it does exist, may change over time. When such a device does exist, acquiring and releasing shared CL/GL objects may be faster on a command queue corresponding to this device than on command queues corresponding to other devices available to an OpenCL context.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. If no device(s) exist corresponding to <i>param_name</i>, the call will not fail, but the value of <i>param_value_size_ret</i> will be zero. Otherwise returns one of the following:</p>

<p>• CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR when an invalid OpenGL context or share group object handle is specified in <i>properties</i>.</p>

<p>•CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR if a context was specified by any of the following means:</p>

<p>•A context was specified for an EGL-based OpenGL ES or OpenGL implementation by setting the attributes <b>CL_GL_CONTEXT_KHR</b> and <b>CL_EGL_DISPLAY_KHR</b>.RE</p>
<p>•A context was specified for a GLX-based OpenGL implementation by setting the attributes <b>CL_GL_CONTEXT_KHR</b> and <b>CL_GLX_DISPLAY_KHR</b>.RE</p>
<p>•A context was specified for a WGL-based OpenGL implementation by setting the attributes <b>CL_GL_CONTEXT_KHR</b> and <b>CL_WGL_HDC_KHR</b>.RE</p><p>and any of the following conditions hold:</p>

<p>•The specified display and context attributes do not identify a valid OpenGL or OpenGL ES context.</p>

<p>• The specified context does not support buffer and renderbuffer objects.</p>

<p>•The specified context is not compatible with the OpenCL context being created (for example, it exists in a physically distinct address space, such as another hardware device; or it does not support sharing data with OpenCL due to implementation restrictions).</p> 
<p>•CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR if a share group was specified for a CGL-based OpenGL implementation by setting the attribute <b>CL_CGL_SHAREGROUP_KHR</b>, and the specified share group does not identify a valid CGL share group object.</p>

<p>•CL_INVALID_OPERATION if a context was specified as described above and any of the following conditions hold:</p>
<p>•A context or share group object was specified for one of CGL, EGL, GLX, or WGL and the OpenGL implementation does not support that window-system binding API.</p>

<p>• More than one of the attributes <b>CL_CGL_SHAREGROUP_KHR</b>, <b>CL_EGL_DISPLAY_KHR</b>, <b>CL_GLX_DISPLAY_KHR</b>, and <b>CL_WGL_HDC_KHR</b> is set to a non-default value.</p>

<p>• Both of the attributes <b>CL_CGL_SHAREGROUP_KHR</b> and <b>CL_GL_CONTEXT_KHR</b> are set to non-default values.</p>

<p>• Any of the devices specified in the <i>devices</i> argument cannot support OpenCL objects which share the data store of an OpenGL object.</p> 
<p>•CL_INVALID_VALUE if an attribute name other than those specified in the table of supported <i>properties</i> for <b>clCreateContext</b>(3clc) is specified in <i>properties</i>.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not <b>CL_CURRENT_DEVICE_FOR_GL_CONTEXT_KHR</b> or <b>CL_DEVICES_FOR_GL_CONTEXT_KHR</b>; or if the size in bytes specified by <i>param_value_size</i> is less than the size of the return type shown above for <b>CL_CURRENT_DEVICE_FOR_GL_CONTEXT_KHR</b> or <b>CL_DEVICES_FOR_GL_CONTEXT_KHR</b>; and <i>param_value</i> is not a NULL value.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateContext</b>(3clc) <b>cl_khr_gl_sharing</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 43, section 9.6.5 - Additions to section 9.8 of the...</p>
