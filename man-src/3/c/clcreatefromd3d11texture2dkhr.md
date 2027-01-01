---
title: "clCreateFromD3D11Texture2DKHR(3)"
name: "clcreatefromd3d11texture2dkhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatefromd3d11texture2dkhr/"
description: "clCreateFromD3D11Texture2DKHR – Creates an OpenCL 2D image object from a subresource of a Direct3D 11 2D texture."
---

<p>clCreateFromD3D11Texture2DKHR – Creates an OpenCL 2D image object from a subresource of a Direct3D 11 2D texture.</p> <h2></h2>
<p><b>cl_mem clCreateFromD3D11Texture2DKHR(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, ID3D11Texture2D *</b><i>resource</i><b>, UINT </b><i>subresource</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>context</i></p>
<p>A valid OpenCL context created from a Direct3D 11 device.</p>
<p><i>flags</i></p>
<p>A bit-field that is used to specify usage information. May be <b>CL_MEM_READ_ONLY</b>, <b>CL_MEM_WRITE_ONLY</b>, or <b>CL_MEM_READ_WRITE</b>. (See the table for <b>clCreateBuffer</b>(3clc) for more information.)</p>
<p><i>resource</i></p>
<p>A pointer to the Direct3D 11 2D texture to share.</p>
<p><i>subresource</i></p>
<p>The subresource of <i>resource</i> to share.</p>
<p><i>errcode_ret</i></p>
<p>An appropriate error code. If errcode_ret is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>The width, height and depth of the returned OpenCL 2D image object are determined by the width, height and depth of subresource <i>subresource</i> of <i>resource</i>. The channel type and order of the returned OpenCL 2D image object is determined by the format of <i>resource</i> as shown in of Direct3D 11 and corresponding OpenCL image formats of <i>resource</i> in <b>clCreateFromD3D11Texture3DKHR</b>(3clc).</p>
<p>This call will increment the internal Direct3D reference count on <i>resource</i>. The internal Direct3D reference count on <i>resource</i> will be decremented when the OpenCL reference count on the returned OpenCL memory object drops to zero.</p>
<p>General information about sharing memory objects with Direct3D 11 follows.</p>
<p>The goal of this extension is to provide interoperability between OpenCL and Direct3D 11. This is designed to function analogously to the OpenGL interoperability. If this extension is supported by an implementation, the string <b>cl_khr_d3d11_sharing</b>(3clc) will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>As currently proposed the interfaces for this extension would be provided in cl_d3d11.h.</p>
<p>This section discusses OpenCL functions that allow applications to use Direct3D 11 resources as OpenCL memory objects. This allows efficient sharing of data between OpenCL and Direct3D 11. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also Direct3D 11 resources. An OpenCL image object may be created from a Direct3D 11 texture resource. An OpenCL buffer object may be created from a Direct3D 11 buffer resource. OpenCL memory objects may be created from Direct3D 11 objects if and only if the OpenCL context has been created from a Direct3D 11 device.</p>
<p>An OpenCL memory object created from a Direct3D 11 resource remains valid as long as the corresponding Direct3D 11 resource has not been deleted. If the Direct3D 11 resource is deleted through the Direct3D 11 API, subsequent use of the OpenCL memory object will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>The successful creation of a cl_context against a Direct3D 11 device specified via the context create parameter <b>CL_CONTEXT_D3D11_DEVICE_KHR</b> will increment the internal Direct3D reference count on the specified Direct3D 11 device. The internal Direct3D reference count on that Direct3D 11 device will be decremented when the OpenCL reference count on the returned OpenCL context drops to zero.</p>
<p>The OpenCL context and corresponding command-queues are dependent on the existence of the Direct3D 11 device from which the OpenCL context was created. If the Direct3D 11 device is deleted through the Direct3D 11 API, subsequent use of the OpenCL context will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>Properties of Direct3D 11 objects may be queried using <b>clGetMemObjectInfo</b>(3clc) and <b>clGetImageInfo</b>(3clc) with <i>param_name</i> <b>CL_MEM_D3D11_RESOURCE_KHR</b> and <b>CL_IMAGE_D3D11_SUBRESOURCE_KHR</b> as described for <b>clGetImageInfo</b>(3clc) and in the information below about accessing mapped regions of a memory object. Accessing mapped regions of a memory object.PP This section describes the behavior of OpenCL commands that access mapped regions of a memory object.</p>
<p>The contents of the region of a memory object and associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) mapped for writing (i.e. <b>CL_MAP_WRITE</b> or <b>CL_MAP_WRITE_INVALIDATE_REGION</b> is set in <i>map_flags</i> argument to <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc)) are considered to be undefined until this region is unmapped.</p>
<p>Multiple commands in command-queues can map a region or overlapping regions of a memory object and associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) for reading (i.e. <i>map_flags</i> = <b>CL_MAP_READ</b>). The contents of the regions of a memory object mapped for reading can also be read by kernels and other OpenCL commands (such as <b>clEnqueueCopyBuffer</b>(3clc)) executing on a device(s).</p>
<p>Mapping (and unmapping) overlapped regions in a memory object and/or associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) for writing is an error and will result in <b>CL_INVALID_OPERATION</b> error returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc).</p>
<p>If a memory object is currently mapped for writing, the application must ensure that the memory object is unmapped before any enqueued kernels or commands that read from or write to this memory object or any of its associated memory objects (sub-buffer or 1D image buffer objects) or its parent object (if the memory object is a sub-buffer or 1D image buffer object) begin execution; otherwise the behavior is undefined.</p>
<p>If a memory object is currently mapped for reading, the application must ensure that the memory object is unmapped before any enqueued kernels or commands that write to this memory object or any of its associated memory objects (sub-buffer or 1D image buffer objects) or its parent object (if the memory object is a sub-buffer or 1D image buffer object) begin execution; otherwise the behavior is undefined.</p>
<p>Accessing the contents of the memory region referred to by the mapped pointer that has been unmapped is undefined.</p>
<p>The mapped pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) can be used as <i>ptr</i> argument value to <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc), <b>clEnqueueReadImage</b>(3clc), and <b>clEnqueueWriteImage</b>(3clc), provided the rules described above are adhered to.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS returns a valid non-zero OpenCL image object and <i>errcode_ret</i> is set to CL_SUCCESS if the image object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid or if <i>subresource</i> is not a valid subresource index for <i>resource</i>.</p>

<p>•CL_INVALID_D3D11_RESOURCE_KHR if <i>resource</i> is not a Direct3D 11 texture resource, if <i>resource</i> was created with the D3D11_USAGE flag D3D11_USAGE_IMMUTABLE, if a <i>resource</i> is a multisampled texture, if <b>cl_mem</b> from subresource <i>subresource</i> of <i>resource</i> has already been created using <b>clCreateFromD3D11Texture2DKHR</b>, or if <i>context</i> was not created against the same Direct3D 11 device from which <i>resource</i> was created.</p>

<p>•CL_INVALID_D3D11_RESOURCE_KHR if <i>resource</i> is not a Direct3D 11 texture object.</p>

<p>•CL_INVALID_IMAGE_FORMAT_DESCRIPTOR if the Direct3D 11 texture format of <i>resource</i> is not a value listed in the table of Direct3D 11 and corresponding OpenCL image formats for <b>clCreateFromD3D11Texture3DKHR</b>(3clc), or if the Direct3D 11 texture format of <i>resource</i> does not map to a supported OpenCL image format.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_d3d11_sharing</b>(3clc), <b>clGetDeviceIDsFromD3D11KHR</b>(3clc), <b>clCreateFromD3D11BufferKHR</b>(3clc), <b>clCreateFromD3D11Texture3DKHR</b>(3clc), <b>clEnqueueAcquireD3D11ObjectsKHR</b>(3clc), <b>clEnqueueReleaseD3D11ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 105, section 9.11.7.4 - Sharing Direct3D 11 Texture and Resources...</p>
