---
title: "clGetDeviceIDsFromD3D11KHR(3)"
name: "clgetdeviceidsfromd3d11khr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetdeviceidsfromd3d11khr/"
description: "clGetDeviceIDsFromD3D11KHR – Querying OpenCL Devices Corresponding to Direct3D 11 Devices."
---

<p>clGetDeviceIDsFromD3D11KHR – Querying OpenCL Devices Corresponding to Direct3D 11 Devices.</p> <h2></h2>
<p><b>cl_int clGetDeviceIDsFromD3D11KHR(cl_platform_id </b><i>platform</i><b>, cl_d3d11_device_source_khr </b><i>d3d_device_source</i><b>, void *</b><i>d3d_object</i><b>, cl_d3d11_device_set_khr </b><i>d3d_device_set</i><b>, cl_uint </b><i>num_entries</i><b>, cl_device_id *</b><i>devices</i><b>, cl_uint *</b><i>num_devices</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>platform</i></p>
<p>Refers to the platform ID returned by <b>clGetPlatformIDs</b>(3clc).</p>
<p><i>d3d_device_source</i></p>
<p>Specifies the type of <i>d3d_object</i> and may be one of the following:.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_d3d_device_source_khr</b></td> <td><b>Type of </b><i>d3d_object</i></td> </tr> <tr> <td><b>CL_D3D11_DEVICE_KHR</b></td> <td>ID3D11Device *</td> </tr> <tr> <td><b>CL_D3D11_DXGI_ADAPTER_KHR</b></td> <td>IDXGIAdapter *</td> </tr>
</table>
 <p><i>d3d_object</i></p>
<p>Specifies the object whose corresponding OpenCL devices are being queried. The type of <i>d3d_object</i> must be as specified in the table above.</p>
<p><i>d3d_device_set</i></p>
<p>Specifies the set of devices to return, and must be one of the following:</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_d3d_device_set_khr</b></td> <td><b>Devices returned in </b><i>devices</i></td> </tr> <tr> <td><b>CL_PREFERRED_DEVICES_FOR_D3D11_KHR</b></td> <td>The OpenCL devices associated with the specified Direct3D object.</td> </tr> <tr> <td><b>CL_ALL_DEVICES_FOR_D3D11_KHR</b></td> <td>All OpenCL devices which may interoperate with the specified Direct3D object. Performance of sharing data on these devices may be considerably less than on the preferred devices.</td> </tr>
</table>
 <p><i>num_entries</i></p>
<p>The number of <b>cl_device_id</b> entries that can be added to <i>devices</i>. If <i>devices</i> is not NULL, the <i>num_entries</i> must be greater than zero.</p>
<p><i>devices</i></p>
<p>Returns a list of OpenCL devices found. The <b>cl_device_id</b> values returned in <i>devices</i> can be used to identify a specific OpenCL device. If <i>devices</i> is NULL, this argument is ignored. The number of OpenCL devices returned is the mininum of the value specified by <i>num_entries</i> and the number of OpenCL devices corresponding to <i>d3d_object</i>.</p>
<p><i>num_devices</i></p>
<p>Returns the number of OpenCL devices available that correspond to <i>d3d_object</i>. If <i>num_devices</i> is NULL, this argument is ignored.</p> <h2>DESCRIPTION</h2>
<p>The OpenCL devices corresponding to a Direct3D 11 device may be queried. The OpenCL devices corresponding to a DXGI adapter may also be queried. The OpenCL devices corresponding to a Direct3D 11 device will be a subset of the OpenCL devices corresponding to the DXGI adapter against which the Direct3D 11 device was created.</p> <h2>NOTES</h2>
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
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise it may return:</p>

<p>•CL_INVALID_PLATFORM if <i>platform</i> is not a valid platform.</p>

<p>•CL_INVALID_VALUE if <i>d3d_device_source</i> is not a valid value, <i>d3d_device_set</i> is not a valid value, <i>num_entries</i> is equal to zero and <i>devices</i> is not NULL, or if both <i>num_devices</i> and <i>devices</i> are NULL.</p>

<p>•CL_DEVICE_NOT_FOUND if no OpenCL devices that correspond to <i>d3d_object</i> were found.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_d3d11_sharing</b>(3clc), <b>clCreateFromD3D11BufferKHR</b>(3clc), <b>clCreateFromD3D11Texture2DKHR</b>(3clc), <b>clCreateFromD3D11Texture3DKHR</b>(3clc), <b>clEnqueueAcquireD3D11ObjectsKHR</b>(3clc), <b>clEnqueueReleaseD3D11ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 102, section 9.11.7.1 - Querying OpenCL Devices Corresponding to Direct3D</p>
