---
title: "clGetDeviceIDsFromD3D10KHR(3)"
name: "clgetdeviceidsfromd3d10khr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetdeviceidsfromd3d10khr/"
description: "clGetDeviceIDsFromD3D10KHR – Querying OpenCL Devices Corresponding to Direct3D 10 Devices."
---

<p>clGetDeviceIDsFromD3D10KHR – Querying OpenCL Devices Corresponding to Direct3D 10 Devices.</p> <h2></h2>
<p><b>cl_int clGetDeviceIDsFromD3D10KHR(cl_platform_id </b><i>platform</i><b>, cl_d3d10_device_source_khr </b><i>d3d_device_source</i><b>, void *</b><i>d3d_object</i><b>, cl_d3d10_device_set_khr </b><i>d3d_device_set</i><b>, cl_uint </b><i>num_entries</i><b>, cl_device_id *</b><i>devices</i><b>, cl_uint *</b><i>num_devices</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>platform</i></p>
<p>Refers to the platform ID returned by <b>clGetPlatformIDs</b>(3clc).</p>
<p><i>d3d_device_source</i></p>
<p>Specifies the type of <i>d3d_object</i> and may be one of the following:.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_d3d_device_source_khr</b></td> <td><b>Type of </b><i>d3d_object</i></td> </tr> <tr> <td><b>CL_D3D10_DEVICE_KHR</b></td> <td><b>ID3D10Device</b> *</td> </tr> <tr> <td><b>CL_D3D10_DXGI_ADAPTER_KHR</b></td> <td><b>IDXGIAdapter</b> *</td> </tr>
</table>
 <p><i>d3d_object</i></p>
<p>Specifies the object whose corresponding OpenCL devices are being queried. The type of <i>d3d_object</i> must be as specified in the table above.</p>
<p><i>d3d_device_set</i></p>
<p>Specifies the set of devices to return, and must be one of the following:</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_d3d_device_set_khr</b></td> <td><b>Devices returned in </b><i>devices</i></td> </tr> <tr> <td><b>CL_PREFERRED_DEVICES_FOR_D3D10_KHR</b></td> <td>The OpenCL devices associated with the specified Direct3D object.</td> </tr> <tr> <td><b>CL_ALL_DEVICES_FOR_D3D10_KHR</b></td> <td>All OpenCL devices which may interoperate with the specified Direct3D object. Performance of sharing data on these devices may be considerably less than on the preferred devices.</td> </tr>
</table>
 <p><i>num_entries</i></p>
<p>The number of <b>cl_device_id</b> entries that can be added to <i>devices</i>. If <i>devices</i> is not NULL, the <i>num_entries</i> must be greater than zero.</p>
<p><i>devices</i></p>
<p>Returns a list of OpenCL devices found. The cl_device_id values returned in <i>devices</i> can be used to identify a specific OpenCL device. If <i>devices</i> is NULL, this argument is ignored. The number of OpenCL devices returned is the mininum of the value specified by <i>num_entries</i> and the number of OpenCL devices corresponding to <i>d3d_object</i>.</p>
<p><i>num_devices</i></p>
<p>Returns the number of OpenCL devices available that correspond to <i>d3d_object</i>. If <i>num_devices</i> is NULL, this argument is ignored.</p> <h2>DESCRIPTION</h2>
<p>The OpenCL devices corresponding to a Direct3D 10 device may be queried. The OpenCL devices corresponding to a DXGI adapter may also be queried. The OpenCL devices corresponding to a Direct3D 10 device will be a subset of the OpenCL devices corresponding to the DXGI adapter against which the Direct3D 10 device was created.</p> <h2>NOTES</h2>
<p>General information about sharing memory objects with Direct3D 10 follows.</p>
<p>The goal of this extension is to provide interoperability between OpenCL and Direct3D 10. This is designed to function analogously to the OpenGL interoperability. If this extension is supported by an implementation, the string &quot;cl_khr_d3d10_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>As currently proposed, the interfaces for this extension would be provided in cl_d3d10.h.</p>
<p>This section discusses OpenCL functions that allow applications to use Direct3D 10 resources as OpenCL memory objects. This allows efficient sharing of data between OpenCL and Direct3D 10. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also Direct3D 10 resources. An OpenCL image object may be created from a Direct3D 10 texture resource. An OpenCL buffer object may be created from a Direct3D 10 buffer resource. OpenCL memory objects may be created from Direct3D 10 objects if and only if the OpenCL context has been created from a Direct3D 10 device. Lifetime of Shared Objects.PP An OpenCL memory object created from a Direct3D 10 resource remains valid as long as the corresponding Direct3D 10 resource has not been deleted. If the Direct3D 10 resource is deleted through the Direct3D 10 API, subsequent use of the OpenCL memory object will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>The successful creation of a cl_context against a Direct3D 10 device specified via the context create parameter <b>CL_CONTEXT_D3D10_DEVICE_KHR</b> will increment the internal Direct3D reference count on the specified Direct3D 10 device. The internal Direct3D reference count on that Direct3D 10 device will be decremented when the OpenCL reference count on the returned OpenCL context drops to zero.</p>
<p>The OpenCL context and corresponding command-queues are dependent on the existence of the Direct3D 10 device from which the OpenCL context was created. If the Direct3D 10 device is deleted through the Direct3D 10 API, subsequent use of the OpenCL context will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise it may return:</p>

<p>•CL_INVALID_PLATFORM if <i>platform</i> is not a valid platform.</p>

<p>•CL_INVALID_VALUE if <i>d3d_device_source</i> is not a valid value, <i>d3d_device_set</i> is not a valid value, <i>num_entries</i> is equal to zero and <i>devices</i> is not NULL, or if both <i>num_devices</i> and <i>devices</i> are NULL.</p>

<p>•CL_DEVICE_NOT_FOUND if no OpenCL devices that correspond to <i>d3d_object</i> were found.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_d3d10_sharing</b>(3clc), <b>clCreateFromD3D10BufferKHR</b>(3clc), <b>clCreateFromD3D10Texture2DKHR</b>(3clc), <b>clCreateFromD3D10Texture3DKHR</b>(3clc), <b>clEnqueueAcquireD3D10ObjectsKHR</b>(3clc), <b>clEnqueueReleaseD3D10ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 71, section 9.9.7.1 - Querying OpenCL Devices Corresponding to... 11...</p>
