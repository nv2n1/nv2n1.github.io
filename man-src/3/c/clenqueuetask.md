---
title: "clEnqueueTask(3)"
name: "clenqueuetask"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuetask/"
description: "clEnqueueTask – Enqueues a command to execute a kernel on a device."
---

<p>clEnqueueTask – Enqueues a command to execute a kernel on a device.</p> <h2></h2>
<p><b>cl_int clEnqueueTask(cl_command_queue </b><i>command_queue</i><b>, cl_kernel </b><i>kernel</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>A valid command-queue. The kernel will be queued for execution on the device associated with <i>command_queue</i>.</p>
<p><i> kernel </i></p>
<p>A valid kernel object. The OpenCL context associated with <i>kernel</i> and <i>command_queue</i> must be the same.</p>
<p><i> </i><i></i><i> num_events_in_wait_list </i>, <i> event_wait_list </i></p>
<p>Sspecify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular kernel execution instance. Event objects are unique and can be used to identify a particular kernel execution instance later on. If <i>event</i> is NULL, no event will be created for this kernel execution instance and therefore it will not be possible for the application to query or queue a wait for this particular kernel execution instance.</p> <h2>NOTES</h2>
<p>The kernel is executed using a single work-item.</p>
<p><b>clEnqueueTask</b> is equivalent to calling <b>clEnqueueNDRangeKernel</b>(3clc) with <i>work_dim</i> = 1, <i>global_work_offset</i> = NULL, <i>global_work_size</i>[0] set to 1, and <i>local_work_size</i>[0] set to 1.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the kernel execution was successfully queued, or one of the errors below:</p>

<p>•CL_INVALID_PROGRAM_EXECUTABLE if there is no successfully built program executable available for device associated with <i>command_queue</i>.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is not a valid kernel object.</p>

<p>•CL_INVALID_CONTEXT if context associated with <i>command_queue</i> and <i>kernel</i> is not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_KERNEL_ARGS if the kernel argument values have not been specified.</p>

<p>•CL_INVALID_WORK_GROUP_SIZE if a work-group size is specified for <i>kernel</i> using the <b></b><b>functionQualifiers</b>(3clc)<b></b> <b>((reqd_work_group_size(X, Y, Z)))</b> qualifier in program source and is not (<b>1</b>, <b>1</b>, <b>1</b>).</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if a sub-buffer object is specified as the value for an argument that is a buffer object and the <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_SIZE if an image object is specified as an argument value and the image dimensions (image width, height, specified or compute row and/or slice pitch) are not supported by device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_FORMAT if an image object is specified as an argument value and the image format (image channel order and data type) is not supported by device associated with <i>queue</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to queue the execution instance of <i>kernel</i> on the command-queue because of insufficient resources needed to execute the kernel.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with image or buffer objects specified as arguments to <i>kernel</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueNDRangeKernel</b>(3clc), <b>clEnqueueNativeKernel</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 172, section 5.8 - Executing Kernels (updated for 1.2 rev 14)</p>
