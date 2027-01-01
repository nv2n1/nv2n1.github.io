---
title: "clEnqueueReadBufferRect(3)"
name: "clenqueuereadbufferrect"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuereadbufferrect/"
description: "clEnqueueReadBufferRect – Enqueue commands to read from a rectangular region from a buffer object to host memory."
---

<p>clEnqueueReadBufferRect – Enqueue commands to read from a rectangular region from a buffer object to host memory.</p> <h2></h2>
<p><b>cl_int clEnqueueReadBufferRect(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>buffer</i><b>, cl_bool </b><i>blocking_read</i><b>, const size_t * </b><i>buffer_origin</i><b>, const size_t * </b><i>host_origin</i><b>, const size_t * </b><i>region</i><b>, size_t </b><i>buffer_row_pitch</i><b>, size_t </b><i>buffer_slice_pitch</i><b>, size_t </b><i>host_row_pitch</i><b>, size_t </b><i>host_slice_pitch</i><b>, void *</b><i>ptr</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>command_queue</i></p>
<p>Refers to the command-queue in which the read command will be queued. <i>command_queue</i> and <i>buffer</i> must be created with the same OpenCL context.</p>
<p><i>buffer</i></p>
<p>Refers to a valid buffer object.</p>
<p><i>blocking_read</i></p>
<p>Indicates if the read operations are <i>blocking</i> or non-blocking.</p><p>If <i>blocking_read</i> is <b>CL_TRUE</b> i.e. the read command is blocking, <b>clEnqueueReadBufferRect</b> does not return until the buffer data has been read and copied into memory pointed to by <i>ptr</i>.</p>
<p>If <i>blocking_read</i> is <b>CL_FALSE</b> i.e. the read command is <i>non-blocking</i>, <b>clEnqueueReadBufferRect</b> queues a non-blocking read command and returns. The contents of the buffer that <i>ptr</i> points to cannot be used until the read command has completed. The <i>event</i> argument argument returns an event object which can be used to query the execution status of the read command. When the read command has completed, the contents of the buffer that <i>ptr</i> points to can be used by the application.</p> <p><i>buffer_origin</i></p>
<p>The (<i>x, y, z</i>) offset in the memory region associated with <i>buffer</i>. For a 2D rectangle region, the <i>z</i> value given by <i>buffer_origin</i>[2] should be 0. The offset in bytes is computed as <i>buffer_origin</i>[2] * <i>buffer_slice_pitch</i> + <i>buffer_origin</i>[1] * <i>buffer_row_pitch</i> + <i>buffer_origin</i>[0].</p>
<p><i>host_origin</i></p>
<p>The (<i>x, y, z</i>) offset in the memory region pointed to by <i>ptr</i>. For a 2D rectangle region, the <i>z</i> value given by <i>host_origin</i>[2] should be 0. The offset in bytes is computed as <i>host_origin</i>[2] * <i>host_slice_pitch</i> + <i>host_origin</i>[1] * <i>host_row_pitch</i> + <i>host_origin</i>[0].</p>
<p><i>region</i></p>
<p>The (<i>width, height, depth</i>) in bytes of the 2D or 3D rectangle being read or written. For a 2D rectangle copy, the <i>depth</i> value given by <i>region</i>[2] should be 1.</p>
<p><i>buffer_row_pitch</i></p>
<p>The length of each row in bytes to be used for the memory region associated with <i>buffer</i>. If <i>buffer_row_pitch</i> is 0, <i>buffer_row_pitch</i> is computed as <i>region</i>[0].</p>
<p><i>buffer_slice_pitch</i></p>
<p>The length of each 2D slice in bytes to be used for the memory region associated with <i>buffer</i>. If <i>buffer_slice_pitch</i> is 0, <i>buffer_slice_pitch</i> is computed as <i>region</i>[1] * <i>buffer_row_pitch</i>.</p>
<p><i>host_row_pitch</i></p>
<p>The length of each row in bytes to be used for the memory region pointed to by <i>ptr</i>. If <i>host_row_pitch</i> is 0, <i>host_row_pitch</i> is computed as <i>region</i>[0].</p>
<p><i>host_slice_pitch</i></p>
<p>The length of each 2D slice in bytes to be used for the memory region pointed to by <i>ptr</i>. If <i>host_slice_pitch</i> is 0, <i>host_slice_pitch</i> is computed as <i>region</i>[1] * <i>host_row_pitch</i>.</p>
<p><i>ptr </i></p>
<p>The pointer to buffer in host memory where data is to be read into.</p>
<p><i> event_wait_list </i>, <i> num_events_in_wait_list </i></p> <p><i>event_wait_list</i> and <i>num_events_in_wait_list</i> specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p> <p><i> event </i></p>
<p>Returns an event object that identifies this particular read command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the event arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>Calling <b>clEnqueueReadBufferRect</b> to read a region of the buffer object with the <i>ptr</i> argument value set to <i>host_ptr</i> and <i>host_origin</i>, <i>buffer_origin</i> values are the same, where <i>host_ptr</i> is a pointer to the memory region specified when the buffer object being read is created with <b>CL_MEM_USE_HOST_PTR</b>, must meet the same requirements given for <b>clEnqueueReadBuffer</b>(3clc).</p>
<p>Calling <b>clEnqueueWriteBufferRect</b> to update the latest bits in a region of the buffer object with the <i>ptr</i> argument value set to <i>host_ptr</i> and <i>host_origin</i>, <i>buffer_origin</i> values are the same, where <i>host_ptr</i> is a pointer to the memory region specified when the buffer object being written is created with <b>CL_MEM_USE_HOST_PTR</b>, must meet the following requirements in order to avoid undefined behavior:</p>

<p>• The host memory region given by (<i>buffer_origin</i><i>region</i>) contains the latest bits when the enqueued write command begins execution.</p>

<p>• The buffer object or memory objects created from this buffer object are not mapped.</p>

<p>• The buffer object or memory objects created from this buffer object are not used by any command-queue until the write command has finished execution.</p>
 <h2>ERRORS</h2>
<p><b>clEnqueueReadBufferRect</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>buffer</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>buffer</i> is not a valid buffer object.</p>

<p>•CL_INVALID_VALUE if the region being read specified by (<i>buffer_origin</i>, <i>region</i>, <i>buffer_row_pitch</i>, <i>buffer_slice_pitch</i>) is out of bounds.</p>

<p>•CL_INVALID_VALUE if <i>ptr</i> is a NULL value.</p>

<p>•CL_INVALID_VALUE if any <i>region</i> array element is 0.</p>

<p>•CL_INVALID_VALUE if <i>buffer_row_pitch</i> is not 0 and is less than <i>region</i>[0].</p>

<p>•CL_INVALID_VALUE if <i>host_row_pitch</i> is not 0 and is less than <i>region</i>[0].</p>

<p>•CL_INVALID_VALUE if <i>buffer_slice_pitch</i> is not 0 and is less than <i>region</i>[1] * <i>buffer_row_pitch</i> and not a multiple of <i>buffer_row_pitch</i>.</p>

<p>•CL_INVALID_VALUE if <i>host_slice_pitch</i> is not 0 and is less than <i>region</i>[1] * <i>host_row_pitch</i> and not a multiple of <i>host_row_pitch</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_EXEC_STATUS_ERROR_FOR_EVENTS_IN_WAIT_LIST if the read and write operations are blocking and the execution status of any of the events in <i>event_wait_list</i> is a negative integer value.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>buffer</i>.</p>

<p>•CL_INVALID_OPERATION if <b>clEnqueueReadBufferRect</b> is called on <i>buffer</i> which has been created with <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_NO_ACCESS</b>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueCopyBuffer</b>(3clc), <b>clEnqueueCopyBufferRect</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc), <b>clEnqueueReadBuffer</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 74, section 5.2.2 - Reading, Writing and Copying Buffer Objects</p>
