---
title: "clSetMemObjectDestructorCallback(3)"
name: "clsetmemobjectdestructorcallback"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clsetmemobjectdestructorcallback/"
description: "clSetMemObjectDestructorCallback – Registers a user callback function with a memory object."
---

<p>clSetMemObjectDestructorCallback – Registers a user callback function with a memory object.</p> <h2></h2>
<p><b>cl_int clSetMemObjectDestructorCallback(cl_mem </b><i>memobj</i><b>, void (CL_CALLBACK *</b><i>pfn_notify</i><b>) (cl_mem <i>memobj</i>, void *</b><i>user_data</i><b>), void *</b><i>user_data</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>memobj</i></p>
<p>A valid memory object.</p>
<p><i>pfn_notify</i></p>
<p>The callback function that can be registered by the application. This callback function may be called asynchronously by the OpenCL implementation. It is the application's responsibility to ensure that the callback function is thread-safe. The parameters to this callback function are:</p>
<p>•<i>memobj</i>: the memory object being deleted. When the user callback is called by the implementation, this memory object is no longer valid. <i>memobj</i> is only provided for reference purposes.</p>

<p>•<i>user_data</i>: a pointer to user supplied data.</p> <p><i>user_data</i></p>
<p>Data which will be passed as the <i>user_data</i> argument when <i>pfn_notify</i> is called. <i>user_data</i> can be NULL.</p> <h2>NOTES</h2>
<p>Each call to <b>clSetMemObjectDestructorCallback</b> registers the specified user callback function on a callback stack associated with <i>memobj</i>. The registered user callback functions are called in the reverse order in which they were registered. The user callback functions are called and then the memory object's resources are freed and the memory object is deleted. This provides a mechanism for the application (and libraries) using <i>memobj</i> to be notified when the memory referenced by <i>host_ptr</i>, specified when the memory object is created and used as the storage bits for the memory object, can be reused or freed.</p>
<p>When the user callback function is called by the implementation, the contents of the memory region pointed to by <i>host_ptr</i> (if the memory object is created with <b>CL_MEM_USE_HOST_PTR</b>) are undefined. The callback function is typically used by the application to either free or reuse the memory region pointed to by <i>host_ptr</i>.</p>
<p>The behavior of calling expensive system routines, OpenCL API calls to create contexts or command-queues, or blocking OpenCL operations from the following list below, in a callback is undefined.</p>

<p>•<b>clFinish</b>(3clc).RE</p>
<p>•<b>clWaitForEvents</b>(3clc).RE</p>
<p>• blocking calls to <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc).RE</p>
<p>• blocking calls to <b>clEnqueueReadImage</b>(3clc) and <b>clEnqueueWriteImage</b>(3clc).RE</p>
<p>• blocking calls to <b>clEnqueueMapBuffer</b>(3clc) and <b>clEnqueueMapImage</b>(3clc).RE</p>
<p>• blocking calls to <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc), or <b>clLinkProgram</b>(3clc).RE</p><p>If an application needs to wait for completion of a routine from the above list in a callback, please use the non-blocking form of the function, and assign a completion callback to it to do the remainder of your work. Note that when a callback (or other code) enqueues commands to a command-queue, the commands are not required to begin execution until the queue is flushed. In standard usage, blocking enqueue calls serve this role by implicitly flushing the queue. Since blocking calls are not permitted in callbacks, those callbacks that enqueue commands on a command queue should either call <b>clFlush</b>(3clc) on the queue before returning or arrange for <b>clFlush</b>(3clc) to be called later on another thread.</p>
<p>The user callback function may not call OpenCL APIs with the memory object for which the callback function is invoked and for such cases the behavior of OpenCL APIs is considered to be undefined.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_MEM_OBJECT if <i>memobj</i> is not a valid memory object.</p>

<p>•CL_INVALID_VALUE if <i>pfn_notify</i> is NULL.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateCommandQueue</b>(3clc), <b>clGetCommandQueueInfo</b>(3clc), <b>clReleaseCommandQueue</b>(3clc), <b>clRetainCommandQueue</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 119, section 5.4.1 - Retaining and Releasing Memory Objects</p>
