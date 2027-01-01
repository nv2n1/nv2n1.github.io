---
title: "clEnqueueFillBuffer(3)"
name: "clenqueuefillbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuefillbuffer/"
description: "clEnqueueFillBuffer – Enqueues a command to fill a buffer object with a pattern of a given pattern size."
---

<p>clEnqueueFillBuffer – Enqueues a command to fill a buffer object with a pattern of a given pattern size.</p> <h2></h2>
<p><b>cl_int clEnqueueFillBuffer(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>buffer</i><b>, const void *</b><i>pattern</i><b>, size_t </b><i>pattern_size</i><b>, size_t </b><i>offset</i><b>, size_t </b><i>size</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>Refers to the command-queue in which the fill command will be queued. The OpenCL context associated with <i>command_queue</i> and <i>buffer</i> must be the same.</p>
<p><i> buffer </i></p>
<p>A valid buffer object.</p>
<p><i> pattern </i></p>
<p>A pointer to the data pattern of size <i>pattern_size</i> in bytes. <i>pattern</i> will be used to fill a region in <i>buffer</i> starting at <i>offset</i> and is <i>size</i> bytes in size. The data pattern must be a scalar or vector integer or floating-point data type. For example, if <i>buffer</i> is to be filled with a pattern of <b>float4</b> values, then <i>pattern</i> will be a pointer to a <b>cl_float4</b> value and <i>pattern_size</i> will be sizeof(cl_float4). The maximum value of <i>pattern_size</i> is the size of the largest integer or floating-point vector data type supported by the OpenCL device. The memory associated with <i>pattern</i> can be reused or freed after the function returns.</p>
<p><i> offset </i></p>
<p>The location in bytes of the region being filled in <i>buffer</i> and must be a multiple of <i>pattern_size</i>.</p>
<p><i> size </i></p>
<p>The size in bytes of region being filled in <i>buffer</i> and must be a multiple of <i>pattern_size</i>.</p>
<p><i> event_wait_list ,</i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular write command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. <b>clEnqueueBarrierWithWaitList</b>(3clc) can be used instead. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>Enqueues a command to fill a buffer object with a pattern of a given pattern size. The usage information which indicates whether the memory object can be read or written by a kernel and/or the host and is given by the <b>cl_mem_flags</b> argument value specified when buffer is created is ignored by <b>clEnqueueFillBuffer</b>.</p> <h2>ERRORS</h2>
<p><b>clEnqueueFillBuffer</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>buffer</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>buffer</i> is not a valid buffer object.</p>

<p>•CL_INVALID_VALUE if <i>offset</i> or <i>offset</i> + <i>size</i> require accessing elements outside the <i>buffer</i> buffer object respectively.</p>

<p>•CL_INVALID_VALUE if <i>pattern</i> is NULL or if <i>pattern_size</i> is 0 or if <i>pattern_size</i> is not one of {1, 2, 4, 8, 16, 32, 64, 128}.</p>

<p>•CL_INVALID_VALUE if <i>offset</i> and <i>size</i> are not a multiple of <i>pattern_size</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>buffer</i> is a sub-buffer object and offset specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>buffer</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueBarrierWithWaitList</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 84, section 5.2.2 - Reading, Writing and Copying Buffer Objects</p>
