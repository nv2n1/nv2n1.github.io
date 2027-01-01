---
title: "clGetDeviceIDsFromDX9MediaAdapterKHR(3)"
name: "clgetdeviceidsfromdx9mediaadapterkhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetdeviceidsfromdx9mediaadapterkhr/"
description: "clGetDeviceIDsFromDX9MediaAdapterKHR – Query a media adapter for any associated OpenCL devices."
---

<p>clGetDeviceIDsFromDX9MediaAdapterKHR – Query a media adapter for any associated OpenCL devices.</p> <h2></h2>
<p><b>cl_int clGetDeviceIDsFromDX9MediaAdapterKHR(cl_platform_id </b><i>platform</i><b>, cl_uint </b><i>num_media_adapters</i><b>, cl_dx9_media_adapter_type_khr *</b><i>media_adapters_type</i><b>, void *</b><i>media_adapters</i><b>, cl_dx9_media_adapter_set_khr </b><i>media_adapter_set</i><b>, cl_uint </b><i>num_entries</i><b>, cl_device_id *</b><i>devices</i><b>, cl_int *</b><i>num_devices</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>platform</i></p>
<p>Refers to the platform ID returned by <b>clGetPlatformIDs</b>(3clc).</p>
<p><i>num_media_adapters</i></p>
<p>The number of media adapters.</p>
<p><i>media_adapters_type</i></p>
<p>An array of <i>num_media_adapters</i> entries. Each entry specifies the type of media adapter and must be one of the values described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_dx9_media_adapter_type_khr</b></td> <td><b>Type of media adapters</b></td> </tr> <tr> <td><b>CL_ADAPTER_D3D9_KHR</b></td> <td>IDirect3DDevice9 *</td> </tr> <tr> <td><b>CL_ADAPTER_D3D9EX_KHR</b></td> <td>IDirect3DDevice9Ex *</td> </tr> <tr> <td><b>CL_ADAPTER_DXVA_KHR</b></td> <td>IDXVAHD_Device *</td> </tr>
</table>
 <p><i>media_adapters</i></p>
<p>An array of <i>num_media_adapters</i> entries. Each entry specifies the actual adapter whose type is specified by <i>media_adapter_type</i>. The <i>media_adapters</i> must be one of the types describes in the table above.</p>
<p><i>media_adapter_set</i></p>
<p>Specifies the set of adapters to return and must be one of the values described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_dx9_media_adapter_set_khr</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_PREFERRED_DEVICES_FOR_MEDIA_ADAPTER_KHR</b></td> <td>The preferred OpenCL devices associated with the media adapter.</td> </tr> <tr> <td><b>CL_ALL_DEVICES_FOR_MEDIA_ADAPTER_KHR</b></td> <td>All OpenCL devices that may interoperate with the media adapter.</td> </tr>
</table>
 <p><i>num_entries</i></p>
<p>The number of cl_device_id entries that can be added to <i>devices</i>. If <i>devices</i> is not NULL, the <i>num_entries</i> must be greater than zero.</p>
<p><i>devices</i></p>
<p>Returns a list of OpenCL devices found that support the list of media adapters specified. The cl_device_id values returned in <i>devices</i> can be used to identify a specific OpenCL device. If <i>devices</i> argument is NULL, this argument is ignored. The number of OpenCL devices returned is the minimum of the value specified by <i>num_entries</i> or the number of OpenCL devices whose type matches <i>device_type</i>.</p>
<p><i>num_devices</i></p>
<p>Returns the number of OpenCL devices. If <i>num_devices</i> is NULL, this argument is ignored.</p> <h2>DESCRIPTION</h2>
<p>Queries a media adapter for any associated OpenCL devices. Adapters with associated OpenCL devices can enable media surface sharing between the two.</p> <h2>NOTES</h2>
<p>The goal of this extension is to allow applications to use media surfaces as OpenCL memory objects. This allows efficient sharing of data between OpenCL and selected adapter APIs (only DX9 for now). If this extension is supported, an OpenCL image object can be created from a media surface and the OpenCL API can be used to execute kernels that read and/or write memory objects that are media surfaces. Note that OpenCL memory objects may be created from the adapter media surface if and only if the OpenCL context has been created from that adapter.</p>
<p>If this extension is supported by an implementation, the string &quot;cl_khr_media_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>As currently proposed the interfaces for this extension would be provided in cl_dx9_media_sharing.h.</p>
<p>This section includes the D3D surface formats that are supported when the adapter type is one of the Direct 3D lineage . Using a D3D surface format not listed here is an error. To extend the use of this extension to support media adapters beyond DirectX9 tables similar to the ones in this section will need to be defined for the surface formats supported by the new media adapter. All implementations that support this extension are required to support the NV12 surface format, the other surface formats supported are the same surface formats that the adapter you are sharing with supports as long as they are listed in the two tables below.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>FOUR CC code</b></td> <td style="text-align: center;"><b>CL image format (channel order, channel data type)</b></td> </tr> <tr> <td style="text-align: center;">FOURCC('N', 'V', '1', '2'), Plane 0</td> <td style="text-align: center;"><b>CL_R, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">FOURCC('N', 'V', '1', '2'), Plane 1</td> <td style="text-align: center;"><b>CL_RG, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">FOURCC('Y', 'V', '1', '2'), Plane 0</td> <td style="text-align: center;"><b>CL_R, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">FOURCC('Y', 'V', '1', '2'), Plane 1</td> <td style="text-align: center;"><b>CL_R, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">FOURCC('Y', 'V', '1', '2'), Plane 2</td> <td style="text-align: center;"><b>CL_R, CL_UNORM_INT8</b></td> </tr>
</table>

<p>In the table above, NV12 Plane 0 corresponds to the luminance (Y) channel and Plane 1 corresponds to the UV channels. The YV12 Plane 0 corresponds to the Y channel, Plane 1 to the U channel and Plane 2 to the V channel. Note that the YUV formats map to <b>CL_R</b> and <b>CL_RG</b> but do not perform any YUV to RGB conversion and vice-versa.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>D3D format</b></td> <td style="text-align: center;"><b>CL image format (channel order, channel data type)</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_R32F</td> <td style="text-align: center;"><b>CL_R, CL_FLOAT</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_R16F</td> <td style="text-align: center;"><b>CL_R, CL_HALF_FLOAT</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_L16</td> <td style="text-align: center;"><b>CL_R, CL_UNORM_INT16</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A8</td> <td style="text-align: center;"><b>CL_A, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_L8</td> <td style="text-align: center;"><b>CL_R, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_G32R32F</td> <td style="text-align: center;"><b>CL_RG, CL_FLOAT</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_G16R16F</td> <td style="text-align: center;"><b>CL_RG, CL_HALF_FLOAT</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_G16R16</td> <td style="text-align: center;"><b>CL_RG, CL_UNORM_INT16</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A8L8</td> <td style="text-align: center;"><b>CL_RG, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A32B32G32R32F</td> <td style="text-align: center;"><b>CL_RGBA, CL_FLOAT</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A16B16G16R16F</td> <td style="text-align: center;"><b>CL_RGBA, CL_HALF_FLOAT</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A16B16G16R16</td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT16</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A8B8G8R8</td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_X8B8G8R8</td> <td style="text-align: center;"><b>CL_RGBA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_A8R8G8B8</td> <td style="text-align: center;"><b>CL_BGRA, CL_UNORM_INT8</b></td> </tr> <tr> <td style="text-align: center;">D3DFMT_X8R8G8B8</td> <td style="text-align: center;"><b>CL_BGRA, CL_UNORM_INT8</b></td> </tr>
</table>

<p>Note that D3D9 format names seem to imply that the order of the color channels are switched relative to OpenCL but this is not the case. For example, layout of channels for each pixel for D3DFMT_A32FB32FG32FR32F is the same as <b>CL_RGBA</b>, <b>CL_FLOAT</b>.</p>
<p>Properties of media surface objects may be queried using <b>clGetMemObjectInfo</b>(3clc) and <b>clGetImageInfo</b>(3clc) with <i>param_name</i> <b>CL_MEM_MEDIA_ADAPTER_TYPE_KHR</b>, <b>CL_MEM_MEDIA_SURFACE_INFO_KHR</b> and <b>CL_IMAGE_MEDIA_SURFACE_PLANE_KHR</b> as described for <b>clGetImageInfo</b>(3clc) and in the information below about accessing mapped regions of a memory object. Accessing mapped regions of a memory object.PP This section describes the behavior of OpenCL commands that access mapped regions of a memory object.</p>
<p>The contents of the region of a memory object and associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) mapped for writing (i.e. <b>CL_MAP_WRITE</b> or <b>CL_MAP_WRITE_INVALIDATE_REGION</b> is set in <i>map_flags</i> argument to <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc)) are considered to be undefined until this region is unmapped.</p>
<p>Multiple commands in command-queues can map a region or overlapping regions of a memory object and associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) for reading (i.e. <i>map_flags</i> = <b>CL_MAP_READ</b>). The contents of the regions of a memory object mapped for reading can also be read by kernels and other OpenCL commands (such as <b>clEnqueueCopyBuffer</b>(3clc)) executing on a device(s).</p>
<p>Mapping (and unmapping) overlapped regions in a memory object and/or associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) for writing is an error and will result in <b>CL_INVALID_OPERATION</b> error returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc).</p>
<p>If a memory object is currently mapped for writing, the application must ensure that the memory object is unmapped before any enqueued kernels or commands that read from or write to this memory object or any of its associated memory objects (sub-buffer or 1D image buffer objects) or its parent object (if the memory object is a sub-buffer or 1D image buffer object) begin execution; otherwise the behavior is undefined.</p>
<p>If a memory object is currently mapped for reading, the application must ensure that the memory object is unmapped before any enqueued kernels or commands that write to this memory object or any of its associated memory objects (sub-buffer or 1D image buffer objects) or its parent object (if the memory object is a sub-buffer or 1D image buffer object) begin execution; otherwise the behavior is undefined.</p>
<p>Accessing the contents of the memory region referred to by the mapped pointer that has been unmapped is undefined.</p>
<p>The mapped pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) can be used as <i>ptr</i> argument value to <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc), <b>clEnqueueReadImage</b>(3clc), and <b>clEnqueueWriteImage</b>(3clc), provided the rules described above are adhered to.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_PLATFORM if <i>platform</i> is not a valid platform.</p>

<p>•CL_INVALID_VALUE if <i>num_media_adapters</i> is zero or if <i>media_adapters_type</i> is NULL or if <i>media_adapters</i> is NULL.</p>

<p>•CL_INVALID_VALUE if any of the entries in <i>media_adapters_type</i> or <i>media_adapters</i> is not a valid value.</p>

<p>•CL_INVALID_VALUE if <i>media_adapter_set</i> is not a valid value.</p>

<p>•CL_INVALID_VALUE if <i>num_entries</i> is equal to zero and <i>devices</i> is not NULL or if both <i>num_devices</i> and <i>devices</i> are NULL.</p>

<p>•CL_DEVICE_NOT_FOUND if no OpenCL devices that correspond to adapters specified in <i>media_adapters</i> and <i>media_adapters_type</i> were found.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_dx9_media_sharing</b>(3clc), <b>clGetDeviceIDsFromDX9MediaAdapterKHR</b>(3clc), <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc), <b>clEnqueueAcquireDX9MediaSurfacesKHR</b>(3clc), <b>clEnqueueReleaseDX9MediaSurfacesKHR</b>(3clc),</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 88, section 9.10.7.1 - Querying OpenCL Devices corresponding....</p>
