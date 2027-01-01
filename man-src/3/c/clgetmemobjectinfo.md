---
title: "clGetMemObjectInfo(3)"
name: "clgetmemobjectinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetmemobjectinfo/"
description: "clGetMemObjectInfo – Get information that is common to all memory objects (buffer and image objects)."
---

<p>clGetMemObjectInfo – Get information that is common to all memory objects (buffer and image objects).</p> <h2></h2>
<p><b>cl_int clGetMemObjectInfo(cl_mem </b><i>memobj</i><b>, cl_mem_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> memobj </i></p>
<p>Specifies the memory object being queried.</p>
<p><i> param_name </i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetMemObjectInfo</b> is described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_mem_info</b></td> <td><b>Return Type</b></td> <td><b>Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_MEM_TYPE</b></td> <td>cl_mem_object_type</td> <td>Returns one of the following values: <b>CL_MEM_OBJECT_BUFFER</b> if <i>memobj</i> is created with <b>clCreateBuffer</b>(3clc) or <b>clCreateSubBuffer</b>(3clc). cl_image_desc.image_type argument value if <i>memobj</i> is created with <b>clCreateImage</b>(3clc).</td> </tr> <tr> <td><b>CL_MEM_FLAGS</b></td> <td>cl_mem_flags</td> <td>Returns the <i>flags</i> argument value specified when <i>memobj</i> is created with <b>clCreateBuffer</b>(3clc), <b>clCreateSubBuffer</b>(3clc), or <b>clCreateImage</b>(3clc). If <i>memobj</i> is a sub-buffer the memory access qualifiers inherited from parent buffer is also returned</td> </tr> <tr> <td><b>CL_MEM_SIZE</b></td> <td>size_t</td> <td>Return actual size of the data store associated with <i>memobj</i> in bytes.</td> </tr> <tr> <td><b>CL_MEM_HOST_PTR</b></td> <td>void *</td> <td>If <i>memobj</i> is created with <b>clCreateBuffer</b>(3clc) or <b>clCreateImage</b>(3clc) and <b>CL_MEM_USE_HOST_PTR</b> is specified in <i>mem_flags</i>, return the <i>host_ptr</i> argument value specified when <i>memobj</i> is created. Otherwise a NULL value is returned. If <i>memobj</i> is created with <b>clCreateSubBuffer</b>(3clc), return the <i>host_ptr</i> + <i>origin</i> value specified when <i>memobj</i> is created. <i>host_ptr</i> is the argument value specified to <b>clCreateBuffer</b>(3clc) and <b>CL_MEM_USE_HOST_PTR</b> is specified in <i>mem_flags</i> for memory object from which <i>memobj</i> is created. Otherwise a NULL value is returned.</td> </tr> <tr> <td><b>CL_MEM_MAP_COUNT</b></td> <td>cl_uint</td> <td>Map count. The map count returned should be considered immediately stale. It is unsuitable for general use in applications. This feature is provided for debugging.</td> </tr> <tr> <td><b>CL_MEM_REFERENCE_COUNT</b></td> <td>cl_uint</td> <td>Return <i>memobj</i> reference count. The reference count returned should be considered immediately stale. It is unsuitable for general use in applications. This feature is provided for identifying memory leaks.</td> </tr> <tr> <td><b>CL_MEM_CONTEXT</b></td> <td>cl_context</td> <td>Return context specified when memory object is created. If <i>memobj</i> is created using <b>clCreateSubBuffer</b>(3clc), the context associated with the memory object specified as the <i>buffer</i> argument to <b>clCreateSubBuffer</b>(3clc) is returned.</td> </tr> <tr> <td><b>CL_MEM_ASSOCIATED_- MEMOBJECT</b></td> <td>cl_mem</td> <td>Return memory object from which <i>memobj</i> is created. This returns the memory object specified as <i>buffer</i> argument to <b>clCreateSubBuffer</b>(3clc). Otherwise a NULL value is returned.</td> </tr> <tr> <td><b>CL_MEM_OFFSET</b></td> <td>size_t</td> <td>Return offset if <i>memobj</i> is a sub-buffer object created using <b>clCreateSubBuffer</b>(3clc). This returns 0 if <i>memobj</i> is not a subbuffer object.</td> </tr> <tr> <td><b>CL_MEM_D3D10_RESOURCE_KHR</b></td> <td>ID3D10Resource *</td> <td>The property being queried (if the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled). If <i>memobj</i> was created using <b>clCreateFromD3D10BufferKHR</b>(3clc), <b>clCreateFromD3D10Texture2DKHR</b>(3clc), or <b>clCreateFromD3D10Texture3DKHR</b>(3clc), returns the <i>resource</i> argument specified when <i>memobj</i> was created.</td> </tr> <tr> <td><b>CL_MEM_DX9_MEDIA_- ADAPTER_TYPE_KHR</b></td> <td>cl_dx9_media_- adapter_type_khr</td> <td>Returns the <b>cl_dx9_media_adapter_type_khr</b> argument value specified when <i>memobj</i> is created using <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc) (If the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported)</td> </tr> <tr> <td><b>CL_MEM_DX9_MEDIA_- SURFACE_INFO_KHR</b></td> <td>cl_dx9_- surface_info_khr</td> <td>Returns the cl_dx9_surface_info_khr argument value specified when <i>memobj</i> is created using <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc) (If the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported)</td> </tr> <tr> <td><b>CL_MEM_D3D11_RESOURCE_KHR</b></td> <td>ID3D11Resource *</td> <td>If the cl_khr_d3d11_sharing extension is supported, If <i>memobj</i> was created using <b>clCreateFromD3D11BufferKHR</b>(3clc), <b>clCreateFromD3D11Texture2DKHR</b>(3clc), or <b>clCreateFromD3D11Texture3DKHR</b>(3clc), returns the <i>resource</i> argument specified when <i>memobj</i> was created.</td> </tr>
</table>
 <p><i> param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> param_value_size </i></p>
<p>Used to specify the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table above.</p>
<p><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data being queried by <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; the size of return type as described in the table above and <i>param_value</i> is not NULL.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>memobj</i> is a not a valid memory object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p>

<p>•CL_INVALID_D3D10_RESOURCE_KHR If the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled and if <i>param_name</i> is <b>CL_MEM_D3D10_RESOURCE_KHR</b> and <i>memobj</i> was not created by the function <b>clCreateFromD3D10BufferKHR</b>(3clc), <b>clCreateFromD3D10Texture2DKHR</b>(3clc), or <b>clCreateFromD3D10Texture3DKHR</b>(3clc).</p>

<p>•CL_INVALID_DX9_MEDIA_SURFACE_KHR if <i>param_name</i> is <b>CL_MEM_DX9_MEDIA_SURFACE_INFO_KHR</b> and <i>memobj</i> was not created by the function <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc) from a Direct3D9 surface. (If the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported)</p>

<p>•CL_INVALID_D3D11_RESOURCE_KHR If the cl_khr_d3d11_sharing extension is supported, if <i>param_name</i> is <b>CL_MEM_D3D11_RESOURCE_KHR</b> and <i>memobj</i> was not created by the function <b>clCreateFromD3D11BufferKHR</b>(3clc), <b>clCreateFromD3D11Texture2DKHR</b>(3clc), or <b>clCreateFromD3D11Texture3DKHR</b>(3clc).&quot;</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetImageInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 125, section 5.4.5 - Memory Object Queries</p>
