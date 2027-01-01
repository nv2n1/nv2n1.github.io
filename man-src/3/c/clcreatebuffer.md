---
title: "clCreateBuffer(3)"
name: "clcreatebuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatebuffer/"
description: "clCreateBuffer – Creates a buffer object."
---

<p>clCreateBuffer – Creates a buffer object.</p> <h2></h2>
<p><b>cl_mem clCreateBuffer(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, size_t </b><i>size</i><b>, void *</b><i>host_ptr</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>context</i></p>
<p>A valid OpenCL context used to create the buffer object.</p>
<p><i>flags</i></p>
<p>A bit-field that is used to specify allocation and usage information such as the memory arena that should be used to allocate the buffer object and how it will be used. The following table describes the possible values for <i>flags</i>. If value specified for <i>flags</i> is 0, the default is used which is <b>CL_MEM_READ_WRITE</b>.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_mem_flags</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_MEM_READ_WRITE</b></td> <td>This flag specifies that the memory object will be read and written by a kernel. This is the default.</td> </tr> <tr> <td><b>CL_MEM_WRITE_ONLY</b></td> <td>This flags specifies that the memory object will be written but not read by a kernel. Reading from a buffer or image object created with <b>CL_MEM_WRITE_ONLY</b> inside a kernel is undefined. <b>CL_MEM_READ_WRITE</b> and <b>CL_MEM_WRITE_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_READ_ONLY</b></td> <td>This flag specifies that the memory object is a read-only memory object when used inside a kernel. Writing to a buffer or image object created with <b>CL_MEM_READ_ONLY</b> inside a kernel is undefined. <b>CL_MEM_READ_WRITE</b> or <b>CL_MEM_WRITE_ONLY</b> and <b>CL_MEM_READ_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_USE_HOST_PTR</b></td> <td>This flag is valid only if <i>host_ptr</i> is not NULL. If specified, it indicates that the application wants the OpenCL implementation to use memory referenced by <i>host_ptr</i> as the storage bits for the memory object. OpenCL implementations are allowed to cache the buffer contents pointed to by <i>host_ptr</i> in device memory. This cached copy can be used when kernels are executed on a device. The result of OpenCL commands that operate on multiple buffer objects created with the same <i>host_ptr</i> or overlapping host regions is considered to be undefined. Refer to the <b>dataTypes</b>(3clc) for <i>host_ptr</i> for memory objects (buffer and images) created using <b>CL_MEM_USE_HOST_PTR</b>.</td> </tr> <tr> <td><b>CL_MEM_ALLOC_HOST_PTR</b></td> <td>This flag specifies that the application wants the OpenCL implementation to allocate memory from host accessible memory. <b>CL_MEM_ALLOC_HOST_PTR</b> and <b>CL_MEM_USE_HOST_PTR</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_COPY_HOST_PTR</b></td> <td>This flag is valid only if <i>host_ptr</i> is not NULL. If specified, it indicates that the application wants the OpenCL implementation to allocate memory for the memory object and copy the data from memory referenced by <i>host_ptr</i>. <b>CL_MEM_COPY_HOST_PTR</b> and <b>CL_MEM_USE_HOST_PTR</b> are mutually exclusive. <b>CL_MEM_COPY_HOST_PTR</b> can be used with <b>CL_MEM_ALLOC_HOST_PTR</b> to initialize the contents of the <b>cl_mem</b> object allocated using host-accessible (e.g. PCIe) memory.</td> </tr> <tr> <td><b>CL_MEM_HOST_WRITE_ONLY</b></td> <td>This flag specifies that the host will only write to the memory object (using OpenCL APIs that enqueue a write or a map for write). This can be used to optimize write access from the host (e.g. enable write combined allocations for memory objects for devices that communicate with the host over a system bus such as PCIe).</td> </tr> <tr> <td><b>CL_MEM_HOST_READ_ONLY</b></td> <td>This flag specifies that the host will only read the memory object (using OpenCL APIs that enqueue a read or a map for read). <b>CL_MEM_HOST_WRITE_ONLY</b> and <b>CL_MEM_HOST_READ_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_HOST_NO_ACCESS</b></td> <td>This flag specifies that the host will not read or write the memory object. <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_READ_ONLY</b> and <b>CL_MEM_HOST_NO_ACCESS</b> are mutually exclusive.</td> </tr>
</table>
 <p><i>size</i></p>
<p>The size in bytes of the buffer memory object to be allocated.</p>
<p><i>host_ptr</i></p>
<p>A pointer to the buffer data that may already be allocated by the application. The size of the buffer that <i>host_ptr</i> points to must be ≥ <i>size</i> bytes.</p>
<p><i>errcode_ret</i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero buffer object and <i>errcode_ret</i> is set to CL_SUCCESS if the buffer object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid as defined in the table above.</p>

<p>•CL_INVALID_BUFFER_SIZE if <i>size</i> is 0. Implementations may return <b>CL_INVALID_BUFFER_SIZE</b> if size is greater than the <b>CL_DEVICE_MAX_MEM_ALLOC_SIZE</b> value specified in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc) for all devices in context.</p>

<p>•CL_INVALID_HOST_PTR if <i>host_ptr</i> is NULL and <b>CL_MEM_USE_HOST_PTR</b> or <b>CL_MEM_COPY_HOST_PTR</b> are set in <i>flags</i> or if <i>host_ptr</i> is not NULL but <b>CL_MEM_COPY_HOST_PTR</b> or <b>CL_MEM_USE_HOST_PTR</b> are not set in <i>flags</i>.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for buffer object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueCopyBuffer</b>(3clc), <b>clCreateSubBuffer</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 66, section 5.2.1 - Creating Buffer Objects</p>
