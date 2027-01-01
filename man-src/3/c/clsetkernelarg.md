---
title: "clSetKernelArg(3)"
name: "clsetkernelarg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clsetkernelarg/"
description: "clSetKernelArg – Used to set the argument value for a specific argument of a kernel."
---

<p>clSetKernelArg – Used to set the argument value for a specific argument of a kernel.</p> <h2></h2>
<p><b>cl_int clSetKernelArg(cl_kernel </b><i>kernel</i><b>, cl_uint </b><i>arg_index</i><b>, size_t </b><i>arg_size</i><b>, const void *</b><i>arg_value</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>kernel</i></p>
<p>A valid kernel object.</p>
<p><i>arg_index</i></p>
<p>The argument index. Arguments to the kernel are referred by indices that go from 0 for the leftmost argument to <i>n</i> - 1, where <i>n</i> is the total number of arguments declared by a kernel.</p>
<p><i>arg_value</i></p>
<p>A pointer to data that should be used as the argument value for argument specified by <i>arg_index</i>. The argument data pointed to by <i>arg_value</i> is copied and the <i>arg_value</i> pointer can therefore be reused by the application after <b>clSetKernelArg</b> returns. The argument value specified is the value used by all API calls that enqueue <i>kernel</i> (<b>clEnqueueNDRangeKernel</b>(3clc) and <b>clEnqueueTask</b>(3clc)) until the argument value is changed by a call to <b>clSetKernelArg</b> for <i>kernel</i>.</p><p>If the argument is a memory object (buffer, image or image array), the <i>arg_value</i> entry will be a pointer to the appropriate buffer, image or image array object. The memory object must be created with the context associated with the kernel object. If the argument is a buffer object, the <i>arg_value</i> pointer can be NULL or point to a NULL value in which case a NULL value will be used as the value for the argument declared as a pointer to <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) or <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) memory in the kernel. If the argument is declared with the <b>local</b>(3clc) qualifier, the <i>arg_value</i> entry must be NULL. If the argument is of type sampler_t, the <i>arg_value</i> entry must be a pointer to the sampler object.</p>
<p>If the argument is declared to be a pointer of a built-in scalar or vector type, or a user defined structure type in the global or constant address space, the memory object specified as argument value must be a buffer object (or NULL). If the argument is declared with the <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) qualifier, the size in bytes of the memory object cannot exceed <b>CL_DEVICE_MAX_CONSTANT_BUFFER_SIZE</b> and the number of arguments declared as pointers to <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) memory cannot exceed <b>CL_DEVICE_MAX_CONSTANT_ARGS</b>.</p>
<p>The memory object specified as argument value must be a 2D image object if the argument is declared to be of type image2d_t. The memory object specified as argument value must be a 3D image object if argument is declared to be of type image3d_t. The memory object specified as argument value must be a 1D image object if the argument is declared to be of type image1d_t. The memory object specified as argument value must be a 1D image buffer object if the argument is declared to be of type image1d_buffer_t. The memory object specified as argument value must be a 1D image array object if argument is declared to be of type image1d_array_t. The memory object specified as argument value must be a 2D image array object if argument is declared to be of type image2d_array_t.</p>
<p>For all other kernel arguments, the <i>arg_value</i> entry must be a pointer to the actual data to be used as argument value.</p> <p><i> arg_size </i></p>
<p>Specifies the size of the argument value. If the argument is a memory object, the size is the size of the buffer or image object type. For arguments declared with the <b>local</b>(3clc) qualifier, the size specified will be the size in bytes of the buffer that must be allocated for the <b>local</b>(3clc) argument. If the argument is of type <b>sampler_t</b>, the <i>arg_size</i> value must be equal to sizeof(cl_sampler). For all other arguments, the size will be the size of argument type.</p> <h2>NOTES</h2>
<p>A kernel object does not update the reference count for objects such as memory, sampler objects specified as argument values by <b>clSetKernelArg</b>. Users may not rely on a kernel object to retain objects specified as argument values to the kernel.</p>
<p>Implementations shall not allow cl_kernel objects to hold reference counts to cl_kernel arguments, because no mechanism is provided for the user to tell the kernel to release that ownership right. If the kernel holds ownership rights on kernel args, that would make it impossible for the user to tell with certainty when he may safely release user allocated resources associated with OpenCL objects such as the cl_mem backing store used with <b>CL_MEM_USE_HOST_PTR</b>.</p>
<p>An OpenCL API call is considered to be <i>thread-safe</i> if the internal state as managed by OpenCL remains consistent when called simultaneously by multiple <i>host</i> threads. OpenCL API calls that are <i>thread-safe</i> allow an application to call these functions in multiple <i>host</i> threads without having to implement mutual exclusion across these <i>host</i> threads i.e. they are also re-entrant-safe.</p>
<p>All OpenCL API calls are thread-safe except <b>clSetKernelArg</b>. <b>clSetKernelArg</b> is safe to call from any host thread, and is safe to call re-entrantly so long as concurrent calls operate on different cl_kernel objects. However, the behavior of the cl_kernel object is undefined if <b>clSetKernelArg</b> is called from multiple host threads on the same cl_kernel object at the same time. Please note that there are additional limitations as to which OpenCL APIs may be called from OpenCL callback functions -- please see section 5.9.</p>
<p>There is an inherent race condition in the design of OpenCL that occurs between setting a kernel argument and using the kernel with <b>clEnqueueNDRangeKernel</b>(3clc) or <b>clEnqueueTask</b>(3clc). Another host thread might change the kernel arguments between when a host thread sets the kernel arguments and then enqueues the kernel, causing the wrong kernel arguments to be enqueued. Rather than attempt to share cl_kernel objects among multiple host threads, applications are strongly encouraged to make additional cl_kernel objects for kernel functions for each host thread.</p> <h2>ERRORS</h2>
<p><b>clSetKernelArg</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is not a valid kernel object.</p>

<p>•CL_INVALID_ARG_INDEX if <i>arg_index</i> is not a valid argument index.</p>

<p>•CL_INVALID_ARG_VALUE if <i>arg_value</i> specified is not a valid value.</p>

<p>•CL_INVALID_MEM_OBJECT for an argument declared to be a memory object when the specified <i>arg_value</i> is not a valid memory object.</p>

<p>•CL_INVALID_SAMPLER for an argument declared to be of type <i>sampler_t</i> when the specified <i>arg_value</i> is not a valid sampler object.</p>

<p>•CL_INVALID_ARG_SIZE if <i>arg_size</i> does not match the size of the data type for an argument that is not a memory object or if the argument is a memory object and <i>arg_size</i> != <b>sizeof(cl_mem)</b> or if <i>arg_size</i> is zero and the argument is declared with the <b>local</b>(3clc) qualifier or if the argument is a sampler and <i>arg_size</i> != <b>sizeof(cl_sampler)</b>.</p>

<p>•CL_INVALID_ARG_VALUE if the argument is an image declared with the <b>read_only</b> qualifier and <i>arg_value</i> refers to an image object created with <i>cl_mem_flags</i> of <b>CL_MEM_WRITE</b> or if the image argument is declared with the <b>write_only</b> qualifier and <i>arg_value</i> refers to an image object created with <i>cl_mem_flags</i> of <b>CL_MEM_READ</b>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h3>Example</h3>
<table> <tr> <td>kernel void image_filter (int n, int m, __constant float *filter_weights, __read_only image2d_t src_image, __write_only image2d_t dst_image) { ... }</td> </tr>
</table>

<p>Argument index values for <b>image_filter</b> will be 0 for <b>n</b>, 1 for <b>m</b>, 2 for <b>filter_weights</b>, 3 for <b>src_image</b> and 4 for <b>dst_image</b>.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernel</b>(3clc), <b>clCreateKernelsInProgram</b>(3clc), <b>clReleaseKernel</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clGetKernelInfo</b>(3clc), <b>clGetKernelWorkGroupInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 160, section 5.7.2 - Setting Kernel Arguments</p>
