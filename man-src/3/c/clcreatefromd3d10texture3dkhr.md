---
title: "clCreateFromD3D10Texture3DKHR(3)"
name: "clcreatefromd3d10texture3dkhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatefromd3d10texture3dkhr/"
description: "clCreateFromD3D10Texture3DKHR – Creates an OpenCL 3D image object from a subresource of a Direct3D 10 3D texture."
---

<p>clCreateFromD3D10Texture3DKHR – Creates an OpenCL 3D image object from a subresource of a Direct3D 10 3D texture.</p> <h2></h2>
<p><b>cl_mem clCreateFromD3D10Texture3DKHR(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, ID3D10Texture3D *</b><i>resource</i><b>, UINT </b><i>subresource</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>context</i></p>
<p>A valid OpenCL context created from a Direct3D 10 device.</p>
<p><i>flags</i></p>
<p>A bit-field that is used to specify usage information. May be <b>CL_MEM_READ_ONLY</b>, <b>CL_MEM_WRITE_ONLY</b>, or <b>CL_MEM_READ_WRITE</b>. (See the table for <b>clCreateBuffer</b>(3clc) for more information.)</p>
<p><i>resource</i></p>
<p>A pointer to the Direct3D 10 3D texture to share.</p>
<p><i>subresource</i></p>
<p>The subresource of <i>resource</i> to share.</p>
<p><i>errcode_ret</i></p>
<p>An appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>The width, height and depth of the returned OpenCL 3D image object are determined by the width, height and depth of subresource <i>subresource</i> of <i>resource</i>. The channel type and order of the returned OpenCL 3D image object is determined by the format of <i>resource</i> as shown below in the table of Direct3D 10 and corresponding OpenCL image formats.</p>
<p>This call will increment the internal Direct3D reference count on <i>resource</i>. The internal Direct3D reference count on <i>resource</i> will be decremented when the OpenCL reference count on the returned OpenCL memory object drops to zero.</p>
<p>Following is a list of Direct3D 10 and corresponding OpenCL image formats.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>DXGI format</b></td> <td><b>CL image format (channel order, channel data type)</b></td> </tr> <tr> <td>DXGI_FORMAT_R32G32B32A32_FLOAT</td> <td>CL_RGBA, CL_FLOAT</td> </tr> <tr> <td>DXGI_FORMAT_R32G32B32A32_UINT</td> <td>CL_RGBA, CL_UNSIGNED_INT32</td> </tr> <tr> <td>DXGI_FORMAT_R32G32B32A32_SINT</td> <td>CL_RGBA, CL_SIGNED_INT32</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R16G16B16A16_FLOAT</td> <td>CL_RGBA, CL_HALF_FLOAT</td> </tr> <tr> <td>DXGI_FORMAT_R16G16B16A16_UNORM</td> <td>CL_RGBA, CL_UNORM_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16G16B16A16_UINT</td> <td>CL_RGBA, CL_UNSIGNED_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16G16B16A16_SNORM</td> <td>CL_RGBA, CL_SNORM_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16G16B16A16_SINT</td> <td>CL_RGBA, CL_SIGNED_INT16</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R8G8B8A8_UNORM</td> <td>CL_RGBA, CL_UNORM_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8G8B8A8_UINT</td> <td>CL_RGBA, CL_UNSIGNED_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8G8B8A8_SNORM</td> <td>CL_RGBA, CL_SNORM_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8G8B8A8_SINT</td> <td>CL_RGBA, CL_SIGNED_INT8</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R32G32_FLOAT</td> <td>CL_RG, CL_FLOAT</td> </tr> <tr> <td>DXGI_FORMAT_R32G32_UINT</td> <td>CL_RG, CL_UNSIGNED_INT32</td> </tr> <tr> <td>DXGI_FORMAT_R32G32_SINT</td> <td>CL_RG, CL_SIGNED_INT32</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R16G16_FLOAT</td> <td>CL_RG, CL_HALF_FLOAT</td> </tr> <tr> <td>DXGI_FORMAT_R16G16_UNORM</td> <td>CL_RG, CL_UNORM_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16G16_UINT</td> <td>CL_RG, CL_UNSIGNED_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16G16_SNORM</td> <td>CL_RG, CL_SNORM_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16G16_SINT</td> <td>CL_RG, CL_SIGNED_INT16</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R8G8_UNORM</td> <td>CL_RG, CL_UNORM_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8G8_UINT</td> <td>CL_RG, CL_UNSIGNED_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8G8_SNORM</td> <td>CL_RG, CL_SNORM_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8G8_SINT</td> <td>CL_RG, CL_SIGNED_INT8</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R32_FLOAT</td> <td>CL_R, CL_FLOAT</td> </tr> <tr> <td>DXGI_FORMAT_R32_UINT</td> <td>CL_R, CL_UNSIGNED_INT32</td> </tr> <tr> <td>DXGI_FORMAT_R32_SINT</td> <td>CL_R, CL_SIGNED_INT32</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R16_FLOAT</td> <td>CL_R, CL_HALF_FLOAT</td> </tr> <tr> <td>DXGI_FORMAT_R16_UNORM</td> <td>CL_R, CL_UNORM_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16_UINT</td> <td>CL_R, CL_UNSIGNED_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16_SNORM</td> <td>CL_R, CL_SNORM_INT16</td> </tr> <tr> <td>DXGI_FORMAT_R16_SINT</td> <td>CL_R, CL_SIGNED_INT16</td> </tr> <tr> <td> </td> <td> </td> </tr> <tr> <td>DXGI_FORMAT_R8_UNORM</td> <td>CL_R, CL_UNORM_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8_UINT</td> <td>CL_R, CL_UNSIGNED_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8_SNORM</td> <td>CL_R, CL_SNORM_INT8</td> </tr> <tr> <td>DXGI_FORMAT_R8_SINT</td> <td>CL_R, CL_SIGNED_INT8</td> </tr>
</table>

<p>General information about sharing memory objects with Direct3D 10 follows.</p>
<p>The goal of this extension is to provide interoperability between OpenCL and Direct3D 10. This is designed to function analogously to the OpenGL interoperability. If this extension is supported by an implementation, the string &quot;cl_khr_d3d10_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>As currently proposed, the interfaces for this extension would be provided in cl_d3d10.h.</p>
<p>This section discusses OpenCL functions that allow applications to use Direct3D 10 resources as OpenCL memory objects. This allows efficient sharing of data between OpenCL and Direct3D 10. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also Direct3D 10 resources. An OpenCL image object may be created from a Direct3D 10 texture resource. An OpenCL buffer object may be created from a Direct3D 10 buffer resource. OpenCL memory objects may be created from Direct3D 10 objects if and only if the OpenCL context has been created from a Direct3D 10 device. Lifetime of Shared Objects.PP An OpenCL memory object created from a Direct3D 10 resource remains valid as long as the corresponding Direct3D 10 resource has not been deleted. If the Direct3D 10 resource is deleted through the Direct3D 10 API, subsequent use of the OpenCL memory object will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>The successful creation of a cl_context against a Direct3D 10 device specified via the context create parameter <b>CL_CONTEXT_D3D10_DEVICE_KHR</b> will increment the internal Direct3D reference count on the specified Direct3D 10 device. The internal Direct3D reference count on that Direct3D 10 device will be decremented when the OpenCL reference count on the returned OpenCL context drops to zero.</p>
<p>The OpenCL context and corresponding command-queues are dependent on the existence of the Direct3D 10 device from which the OpenCL context was created. If the Direct3D 10 device is deleted through the Direct3D 10 API, subsequent use of the OpenCL context will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS returns a valid non-zero OpenCL buffer object and <i>errcode_ret</i> is set to CL_SUCCESS if the buffer object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid or if <i>subresource</i> is not a valid subresource index for <i>resource</i>.</p>

<p>•CL_INVALID_D3D10_RESOURCE_KHR if <i>resource</i> is not a Direct3D 10 texture resource, if <i>resource</i> was created with the <b>D3D10_USAGE</b> flag <b>D3D10_USAGE_IMMUTABLE</b>, if a <i>resource</i> is a multisampled texture, if <b>cl_mem</b> from subresource <i>subresource</i> of <i>resource</i> has already been created using <b>clCreateFromD3D10Texture3DKHR</b>, or if <i>context</i> was not created against the same Direct3D 10 device from which <i>resource</i> was created.</p>

<p>•CL_INVALID_IMAGE_FORMAT_DESCRIPTOR if the Direct3D 10 texture format of <i>resource</i> is not a value listed in the above table of Direct3D 10 and corresponding OpenCL image formats, or if the Direct3D 10 texture format of <i>resource</i> does not map to a supported OpenCL image format.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_d3d10_sharing</b>(3clc), <b>clGetDeviceIDsFromD3D10KHR</b>(3clc), <b>clCreateFromD3D10BufferKHR</b>(3clc), <b>clCreateFromD3D10Texture2DKHR</b>(3clc), <b>clEnqueueAcquireD3D10ObjectsKHR</b>(3clc), <b>clEnqueueReleaseD3D10ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 75, section 9.9.7.4 - Sharing Direct3D 10 Texture and...</p>
