---
title: "clEnqueueNativeKernel(3)"
name: "clenqueuenativekernel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuenativekernel/"
description: "clEnqueueNativeKernel – Enqueues a command to execute a native C/C++ function not compiled using the OpenCL compiler."
---

<p>clEnqueueNativeKernel – Enqueues a command to execute a native C/C++ function not compiled using the OpenCL compiler.</p> <h2></h2>
<p><b>cl_int clEnqueueNativeKernel(cl_command_queue </b><i>command_queue</i><b>, void </b><i>(*user_func)(void *)</i><b>, void *</b><i>args</i><b>, size_t </b><i>cb_args</i><b>, cl_uint </b><i>num_mem_objects</i><b>, const cl_mem *</b><i>mem_list</i><b>, const void *</b><i>*args_mem_loc</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>A valid command-queue. A native user function can only be executed on a command-queue created on a device that has <b>CL_EXEC_NATIVE_KERNEL</b> capability set in <b>CL_DEVICE_EXECUTION_CAPABILITIES</b> as specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc).</p>
<p><i> user_func </i></p>
<p>A pointer to a host-callable user function.</p>
<p><i> args </i></p>
<p>A pointer to the args list that <i>user_func</i> should be called with.</p>
<p><i> cb_args </i></p>
<p>The size in bytes of the args list that <i>args</i> points to.</p><p>The data pointed to by <i>args</i> and <i>cb_args</i> bytes in size will be copied and a pointer to this copied region will be passed to <i>user_func</i>. The copy needs to be done because the memory objects (<b>cl_mem</b> values) that <i>args</i> may contain need to be modified and replaced by appropriate pointers to global memory. When <b>clEnqueueNativeKernel</b> returns, the memory region pointed to by <i>args</i> can be reused by the application.</p> <p><i> num_mem_objects </i></p>
<p>The number of buffer objects that are passed in <i>args</i>.</p>
<p><i> mem_list </i></p>
<p>A list of valid buffer objects, if <i>num_mem_objects</i> &gt; 0. The buffer object values specified in <i>mem_list</i> are memory object handles (<b>cl_mem</b> values) returned by <b>clCreateBuffer</b>(3clc) or NULL.</p>
<p><i> args_mem_loc </i></p>
<p>A pointer to appropriate locations that <i>args</i> points to where memory object handles (<b>cl_mem</b> values) are stored. Before the user function is executed, the memory object handles are replaced by pointers to global memory.</p>
<p><i> </i><i></i><i> event_wait_list </i> and <i> </i><i></i><i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p> <h2>NOTES</h2>
<p>The total number of read-only images specified as arguments to a kernel cannot exceed <b>CL_DEVICE_MAX_READ_IMAGE_ARGS</b>. Each 2D image array argument to a kernel declared with the read_only qualifier counts as one image.</p>
<p>The total number of write-only images specified as arguments to a kernel cannot exceed <b>CL_DEVICE_MAX_WRITE_IMAGE_ARGS</b>. Each 2D image array argument to a kernel declared with the write-only qualifier counts as one image.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the user function execution instance was successfully queued, or one of the errors below:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if context associated with <i>command_queue</i> and events in <i>event-wait_list</i> are not the same.</p>

<p>•CL_INVALID_VALUE if <i>user_func</i> is NULL.</p>

<p>•CL_INVALID_VALUE if <i>args</i> is a NULL value and <i>cb_args</i> &gt; 0, or if <i>args</i> is a NULL value and <i>num_mem_objects</i> &gt; 0.</p>

<p>•CL_INVALID_VALUE if <i>args</i> is not NULL and <i>cb_args</i> is 0.</p>

<p>•CL_INVALID_VALUE if <i>num_mem_objects</i> &gt; 0 and <i>mem_list</i> or <i>args_mem_loc</i> are NULL.</p>

<p>•CL_INVALID_VALUE if <i>num_mem_objects</i> = 0 and <i>mem_list</i> or <i>args_mem_loc</i> are not NULL.</p>

<p>•CL_INVALID_OPERATION if the device associated with <i>command_queue</i> cannot execute the native kernel.</p>

<p>•CL_INVALID_MEM_OBJECT if one or more memory objects specified in <i>mem_list</i> are not valid or are not buffer objects.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to queue the execution instance of <i>kernel</i> on the command-queue because of insufficient resources needed to execute the kernel.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with buffer objects specified as arguments to <i>kernel</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueNDRangeKernel</b>(3clc), <b>clEnqueueNativeKernel</b>(3clc), <b>clCreateCommandQueue</b>(3clc), <b>clCreateBuffer</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 174, section 5.8 - Executing Kernels (updated for 1.2 rev 14)</p>
