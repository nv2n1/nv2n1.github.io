---
title: "clGetDeviceIDs(3)"
name: "clgetdeviceids"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetdeviceids/"
description: "clGetDeviceIDs – Obtain the list of devices available on a platform."
---

<p>clGetDeviceIDs – Obtain the list of devices available on a platform.</p> <h2></h2>
<p><b>cl_int clGetDeviceIDs(cl_platform_id </b><i>platform</i><b>, cl_device_type </b><i>device_type</i><b>, cl_uint </b><i>num_entries</i><b>, cl_device_id *</b><i>devices</i><b>, cl_uint *</b><i>num_devices</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>platform</i></p>
<p>Refers to the platform ID returned by <b>clGetPlatformIDs</b>(3clc) or can be NULL. If <i>platform</i> is NULL, the behavior is implementation-defined.</p>
<p><i>device_type</i></p>
<p>A bitfield that identifies the type of OpenCL device. The <i>device_type</i> can be used to query specific OpenCL devices or all OpenCL devices available. The valid values for <i>device_type</i> are specified in the following table.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_device_type</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_DEVICE_TYPE_CPU</b></td> <td>An OpenCL device that is the host processor. The host processor runs the OpenCL implementations and is a single or multi-core CPU.</td> </tr> <tr> <td><b>CL_DEVICE_TYPE_GPU</b></td> <td>An OpenCL device that is a GPU. By this we mean that the device can also be used to accelerate a 3D API such as OpenGL or DirectX.</td> </tr> <tr> <td><b>CL_DEVICE_TYPE_ACCELERATOR</b></td> <td>Dedicated OpenCL accelerators (for example the IBM CELL Blade). These devices communicate with the host processor using a peripheral interconnect such as PCIe.</td> </tr> <tr> <td><b>CL_DEVICE_TYPE_CUSTOM</b></td> <td>Dedicated accelerators that do not support programs written in OpenCL C.</td> </tr> <tr> <td><b>CL_DEVICE_TYPE_DEFAULT</b></td> <td>The default OpenCL device in the system. The default device cannot be a <b>CL_DEVICE_TYPE_CUSTOM</b> device.</td> </tr> <tr> <td><b>CL_DEVICE_TYPE_ALL</b></td> <td>All OpenCL devices available in the system except <b>CL_DEVICE_TYPE_CUSTOM</b> devices.</td> </tr>
</table>
 <p><i>num_entries</i></p>
<p>The number of <b>cl_device_id</b> entries that can be added to <i>devices</i>. If <i>devices</i> is not NULL, the <i>num_entries</i> must be greater than zero.</p>
<p><i>devices</i></p>
<p>A list of OpenCL devices found. The <b>cl_device_id</b> values returned in <i>devices</i> can be used to identify a specific OpenCL device. If <i>devices</i> argument is NULL, this argument is ignored. The number of OpenCL devices returned is the mininum of the value specified by <i>num_entries</i> or the number of OpenCL devices whose type matches <i>device_type</i>.</p>
<p><i>num_devices</i></p>
<p>The number of OpenCL devices available that match <i>device_type</i>. If <i>num_devices</i> is NULL, this argument is ignored.</p> <h2>NOTES</h2>
<p><b>clGetDeviceIDs</b> may return all or a subset of the actual physical devices present in the platform and that match <i>device_type</i>.</p> <h2>ERRORS</h2>
<p><b>clGetDeviceIDs</b> returns CL_SUCCESS if the function is executed successfully. Otherwise it returns one of the following:</p>

<p>•CL_INVALID_PLATFORM if <i>platform</i> is not a valid platform.</p>

<p>•CL_INVALID_DEVICE_TYPE if <i>device_type</i> is not a valid value.</p>

<p>•CL_INVALID_VALUE if <i>num_entries</i> is equal to zero and <i>devices</i> is not NULL or if both <i>num_devices</i> and <i>devices</i> are NULL.</p>

<p>•CL_DEVICE_NOT_FOUND if no OpenCL devices that matched <i>device_type</i> were found.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetDeviceInfo</b>(3clc), <b>clGetPlatformIDs</b>(3clc), <b>clCreateContext</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 35, section 4.2 - Querying Devices</p>
