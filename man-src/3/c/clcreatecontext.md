---
title: "clCreateContext(3)"
name: "clcreatecontext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatecontext/"
description: "clCreateContext – Creates an OpenCL context."
---

<p>clCreateContext – Creates an OpenCL context.</p> <h2></h2>
<p><b>cl_context clCreateContext(const cl_context_properties *</b><i>properties</i><b>, cl_uint </b><i>num_devices</i><b>, const cl_device_id *</b><i>devices</i><b>, (void CL_CALLBACK *</b><i>pfn_notify)</i><b> ( .sp .nf const char *errinfo, const void *private_info, size_t cb, void *user_data .fi ), void *</b><i>user_data</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>An OpenCL context is created with one or more devices. Contexts are used by the OpenCL runtime for managing objects such as command-queues, memory, program and kernel objects and for executing kernels on one or more devices specified in the context.</p> <h2>PARAMETERS</h2>
<p>properties</p>
<p>Specifies a list of context property names and their corresponding values. Each property name is immediately followed by the corresponding desired value. The list is terminated with 0. <i>properties</i> can be NULL in which case the platform that is selected is implementation-defined. The list of supported <i>properties</i> is described in the table below.</p><p>If the extension <b>cl_khr_dx9_media_sharing</b>(3clc) is enabled, then <i>properties</i> specifies a list of context property names and their corresponding values. Each property is followed immediately by the corresponding desired value. The list is terminated with zero. If a property is not specified in <i>properties</i>, then its default value (listed in the table below) is used (it is said to be specified implicitly). If <i>properties</i> is NULL or empty (points to a list whose first value is zero), all attributes take on their default values.</p>
<p>If the extension <b>cl_khr_d3d10_sharing</b>(3clc) is enabled, then <i>properties</i> specifies a list of context property names and their corresponding values. Each property is followed immediately by the corresponding desired value. The list is terminated with zero. if a property is not specified in <i>properties</i>, then its default value is used (it is said to be specified implicitly). If <i>properties</i> is NULL or empty (points to a list whose first value is zero), all attributes take on their default value.</p>
<p>If the extension <b>cl_khr_gl_sharing</b>(3clc) is enabled, then <i>properties</i> points to an attribute list, which is a array of ordered &lt;attribute name, value&gt; pairs terminated with zero. If an attribute is not specified in <i>properties</i>, then its default value is used (it is said to be specified implicitly). If <i>properties</i> is NULL or empty (points to a list whose first value is zero), all attributes take on their default values..</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>cl_context_properties enum</b></td> <td><b>Property value</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_CONTEXT_PLATFORM</b></td> <td>cl_platform_id</td> <td>Specifies the platform to use.</td> </tr> <tr> <td><b>CL_CONTEXT_INTEROP_USER_SYNC</b></td> <td>cl_bool</td> <td>Specifies whether the user is responsible for synchronization between OpenCL and other APIs. Please refer to the specific sections in the OpenCL 1.2 extension specification that describe sharing with other APIs for restrictions on using this flag. If <b>CL_CONTEXT_INTEROP_USER_</b> SYNC is not specified, a default of <b>CL_FALSE</b> is assumed.</td> </tr> <tr> <td><b>CL_CONTEXT_D3D10_DEVICE_KHR</b></td> <td>ID3D10Device*</td> <td>If the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled, specifies the <b>ID3D10Device</b>* to use for Direct3D 10 interoperability. The default value is NULL.</td> </tr> <tr> <td><b>CL_GL_CONTEXT_KHR</b></td> <td>0, OpenGL context handle</td> <td>OpenGL context to associated the OpenCL context with (available if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled)</td> </tr> <tr> <td><b>CL_EGL_DISPLAY_KHR</b></td> <td><b>EGL_NO_DISPLAY</b>, <b>EGLDisplay</b> handle</td> <td>EGLDisplay an OpenGL context was created with respect to (available if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled)</td> </tr> <tr> <td><b>CL_GLX_DISPLAY_KHR</b></td> <td>None, X handle</td> <td>X Display an OpenGL context was created with respect to (available if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled)</td> </tr> <tr> <td><b>CL_CGL_SHAREGROUP_KHR</b></td> <td>0, CGL share group handle</td> <td>CGL share group to associate the OpenCL context with (available if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled)</td> </tr> <tr> <td><b>CL_WGL_HDC_KHR</b></td> <td>0, HDC handle</td> <td>HDC an OpenGL context was created with respect to (available if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled)</td> </tr> <tr> <td><b>CL_CONTEXT_ADAPTER_D3D9_KHR</b></td> <td>IDirect3DDevice9 *</td> <td>Specifies an <b>IDirect3DDevice9</b> to use for D3D9 interop (if the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported).</td> </tr> <tr> <td><b>CL_CONTEXT_ADAPTER_D3D9EX_KHR</b></td> <td>IDirect3DDeviceEx*</td> <td>Specifies an <b>IDirect3DDevice9Ex</b> to use for D3D9 interop (if the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported).</td> </tr> <tr> <td><b>CL_CONTEXT_ADAPTER_DXVA_KHR</b></td> <td>IDXVAHD_Device *</td> <td>Specifies an <b>IDXVAHD_Device</b> to use for DXVA interop (if the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported).</td> </tr> <tr> <td><b>CL_CONTEXT_D3D11_DEVICE_KHR</b></td> <td>ID3D11Device *</td> <td>Specifies the <b>ID3D11Device</b> * to use for Direct3D 11 interoperability. The default value is NULL.</td> </tr>
</table>
 <p><i>num_devices</i></p>
<p>The number of devices specified in the <i>devices</i> argument.</p>
<p><i>devices</i></p>
<p>A pointer to a list of unique devices returned by <b>clGetDeviceIDs</b>(3clc) or sub-devices created by <b>clCreateSubDevices</b>(3clc) for a platform.</p>
<p><i>pfn_notify</i></p>
<p>A callback function that can be registered by the application. This callback function will be used by the OpenCL implementation to report information on errors during context creation as well as errors that occur at runtime in this context. This callback function may be called asynchronously by the OpenCL implementation. It is the application's responsibility to ensure that the callback function is thread-safe. If <i>pfn_notify</i> is NULL, no callback function is registered. The parameters to this callback function are:</p><p><i>errinfo</i> is a pointer to an error string.</p>
<p><i>private_info</i> and <i>cb</i> represent a pointer to binary data that is returned by the OpenCL implementation that can be used to log additional information helpful in debugging the error.</p>
<p><i>user_data</i> is a pointer to user supplied data.</p>
<p>NOTE: There are a number of cases where error notifications need to be delivered due to an error that occurs outside a context. Such notifications may not be delivered through the <i>pfn_notify</i> callback. Where these notifications go is implementation-defined.</p> <p><i>user_data</i></p>
<p>Passed as the <i>user_data</i> argument when <i>pfn_notify</i> is called. <i>user_data</i> can be NULL.</p>
<p><i>errcode_ret</i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p><b>clCreateContext</b> and <b>clCreateContextFromType</b>(3clc) perform an implicit retain. This is very helpful for 3rd party libraries, which typically get a context passed to them by the application. However, it is possible that the application may delete the context without informing the library. Allowing functions to attach to (i.e. retain) and release a context solves the problem of a context being used by a library no longer being valid.</p> <h2>ERRORS</h2>
<p><b>clCreateContext</b> returns a valid non-zero context and <i>errcode_ret</i> is set to CL_SUCCESS if the context is created successfully. Otherwise, it returns NULL value with the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_PLATFORM if <i>properties</i> is NULL and no platform could be selected or if platform value specified in <i>properties</i> is not a valid platform. (If the extension <b>cl_khr_gl_sharing</b>(3clc) is enabled, then this error is replaced with <b>CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR</b>; see below.)</p>

<p>•CL_INVALID_PROPERTY if context property name in <i>properties</i> is not a supported property name, if the value specified for a supported property name is not valid, or if the same property name is specified more than once. However if the extension <b>cl_khr_gl_sharing</b>(3clc) is enabled, then <b>CL_INVALID_PROPERTY</b> is returned if an attribute name other than those listed in the table for <i>properties</i> above or if <b>CL_CONTEXT_INTEROP_USER_SYNC</b> is specified in <i>properties</i>.</p>

<p>•CL_INVALID_PROPERTY if an attribute name other than those specified in table 4.5 or if <b>CL_CONTEXT_INTEROP_USER_SYNC</b> is specified in properties.</p>

<p>•CL_INVALID_VALUE if <i>devices</i> is NULL; if <i>num_devices</i> is equal to zero; or if <i>pfn_notify</i> is NULL but <i>user_data</i> is not NULL.</p>

<p>•CL_INVALID_DEVICE if <i>devices</i> contains an invalid device.</p>

<p>•CL_INVALID_OPERATION if Direct3D 10 interoperability is specified by setting <b>CL_INVALID_D3D10_DEVICE_KHR</b> to a non-NULL value, and interoperability with another graphics API is also specified (if the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled).</p>

<p>•CL_DEVICE_NOT_AVAILABLE if a device in <i>devices</i> is currently not available even though the device was returned by <b>clGetDeviceIDs</b>(3clc).</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p>

<p>•CL_INVALID_D3D10_DEVICE_KHR if the Direct3D 10 device specified for interoperability is not compatible with the devices against which the context is to be created (if the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled).</p>

<p>•CL_INVALID_D3D10_DEVICE_KHR if the value of the property <b>CL_CONTEXT_D3D10_DEVICE_KHR</b> is non-NULL and does not specify a valid Direct3D 10 device with which the <i>cl_device_ids</i> against which this context is to be created may interoperate (if the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled).</p>

<p>•CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR when an invalid OpenGL context or share group object handle is specified in <i>properties</i> (only if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled).</p>

<p>•CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR if no OpenGL or OpenGL ES context or share group is specified in the attribute list given to <b>clCreateContext</b>(3clc) and any of the commands in section 9.7 are called. (if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled)</p>

<p>•CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled and if a context was specified by any of the following means:</p>

<p>• A context specified for an EGL-based OpenGL ES or OpenGL implementation by setting the attributes <b>CL_GL_CONTEXT_KHR</b> and <b>CL_EGL_DISPLAY_KHR</b>.</p>

<p>• A context was specified for a GLX-based OpenGL implementation by setting the attributes <b>CL_GL_CONTEXT_KHR</b> and <b>CL_GLX_DISPLAY_KHR</b>.</p>

<p>• A context was specified for a WGL-based OpenGL implementation by setting the attributes <b>CL_GL_CONTEXT_KHR</b> and <b>CL_WGL_HDC_KHR</b>.</p>
<p>and any of the following conditions hold:</p>

<p>• The specified display and context attributes do not identify a valid OpenGL or OpenGL ES context.</p>

<p>• The specified context does not support buffer and renderbuffer objects.</p>

<p>• The specified context is not compatible with the OpenCL context being created (for example, it exists in a physically distinct address space, such as another hardware device, or does not support sharing data with OpenCL due to implementation restrictions).</p> 
<p>•CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR if a share group was specified for a CGL-based OpenGL implementation by setting the attribute <b>CL_CGL_SHAREGROUP_KHR</b>, and the specified share group does not identify a valid CGL share group object (if the <b>cl_khr_gl_sharing</b>(3clc) extension is enabled).</p>

<p>•CL_INVALID_OPERATION if a context was specified as described above and any of the following conditions hold:</p>

<p>• A context or share group object was specified for one of CGL, EGL, GLX, or WGL and the OpenGL implementation does not support that window-system binding API.</p>

<p>• More than one of the attributes <b>CL_CGL_SHAREGROUP_KHR</b>, <b>CL_EGL_DISPLAY_KHR</b>, <b>CL_GLX_DISPLAY_KHR</b>, and <b>CL_WGL_HDC_KHR</b> is set to a non-default value.</p>

<p>• Both of the attributes <b>CL_CGL_SHAREGROUP_KHR</b> and <b>CL_GL_CONTEXT_KHR</b> are set to non-default values.</p>

<p>• Any of the devices specified in the devices argument cannot support OpenCL objects which share the data store of an OpenGL object, as described in section 9.7.</p> 
<p>•CL_INVALID_DX9_MEDIA_ADAPTER_KHR if the media adapter specified for interoperability is not compatible with the devices against which the context is to be created (only if the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported).</p>

<p>•CL_INVALID_ADAPTER_KHR if any of the values of the properties <b>CL_CONTEXT_ADAPTER_D3D9_KHR</b>, <b>CL_CONTEXT_ADAPTER_D3D9EX_KHR</b> or <b>CL_CONTEXT_ADAPTER_DXVA_KHR</b> is non-NULL and does not specify a valid media adapter with which the cl_device_ids against which this context is to be created may interoperate (only if the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported).</p>

<p>•CL_INVALID_OPERATION if interoperability is specified by setting <b>CL_CONTEXT_ADAPTER_D3D9_KHR</b>, <b>CL_CONTEXT_ADAPTER_D3D9EX_KHR</b> or <b>CL_CONTEXT_ADAPTER_DXVA_KHR</b> to a non-NULL value, and interoperability with another graphics API is also specified (only if the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported).</p>

<p>•CL_INVALID_OPERATION if Direct3D 11 interoperability is specified by setting <b>CL_INVALID_D3D11_DEVICE_KHR</b> to a non-NULL value, and interoperability with another graphics API is also specified (only if the <b>cl_khr_d3d11_sharing</b>(3clc) extension is supported).</p>

<p>•CL_INVALID_D3D11_DEVICE_KHR if the value of the property <b>CL_CONTEXT_D3D11_DEVICE_KHR</b> is non-NULL and does not specify a valid Direct3D 11 device with which the <i>cl_device_ids</i> against which this context is to be created may interoperate (only if the <b>cl_khr_d3d11_sharing</b>(3clc) extension is supported).</p>

<p>•CL_INVALID_D3D11_DEVICE_KHR if the Direct3D 11 device specified for interoperability is not compatible with the devices against which the context is to be created (only if the <b>cl_khr_d3d11_sharing</b>(3clc) extension is supported).</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetDeviceIDs</b>(3clc), <b>clCreateContextFromType</b>(3clc), <b>clRetainContext</b>(3clc), <b>clReleaseContext</b>(3clc), <b>clGetContextInfo</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 54, section 4.4 - Contexts</p>
