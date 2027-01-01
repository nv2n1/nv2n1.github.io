---
title: "clEnqueueCopyBufferRect(3)"
name: "clenqueuecopybufferrect"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuecopybufferrect/"
description: "clEnqueueCopyBufferRect – Enqueues a command to copy a rectangular region from a buffer object to another buffer object."
---

<p>clEnqueueCopyBufferRect – Enqueues a command to copy a rectangular region from a buffer object to another buffer object.</p> <h2></h2>
<p><b>cl_int clEnqueueCopyBufferRect(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>src_buffer</i><b>, cl_mem </b><i>dst_buffer</i><b>, const size_t *</b><i>src_origin</i><b>, const size_t *</b><i>dst_origin</i><b>, const size_t *</b><i>region</i><b>, size_t </b><i>src_row_pitch</i><b>, size_t </b><i>src_slice_pitch</i><b>, size_t </b><i>dst_row_pitch</i><b>, size_t </b><i>dst_slice_pitch</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>The command-queue in which the copy command will be queued. The OpenCL context associated with <i>command_queue</i>, <i>src_buffer</i>, and <i>dst_buffer</i> must be the same.</p>
<p><i> src_origin </i></p>
<p>The (<i>x, y, z</i>) offset in the memory region associated with <i>src_buffer</i>. For a 2D rectangle region, the <i>z</i> value given by <i>src_origin</i>[2] should be 0. The offset in bytes is computed as <i>src_origin</i>[2] * <i>src_slice_pitch</i> + <i>src_origin</i>[1] * <i>src_row_pitch</i> + <i>src_origin</i>[0].</p>
<p><i> dst_origin </i></p>
<p>The (<i>x, y, z</i>) offset in the memory region associated with <i>dst_buffer</i>. For a 2D rectangle region, the <i>z</i> value given by <i>dst_origin</i>[2] should be 0. The offset in bytes is computed as <i>dst_origin</i>[2] * <i>dst_slice_pitch</i> + <i>dst_origin</i>[1] * <i>dst_row_pitch</i> + <i>dst_origin</i>[0].</p>
<p><i>region</i></p>
<p>The (<i>width, height, depth</i>) in bytes of the 2D or 3D rectangle being copied. For a 2D rectangle, the <i>depth</i> value given by <i>region</i>[2] should be 1.</p>
<p><i>src_row_pitch</i></p>
<p>The length of each row in bytes to be used for the memory region associated with <i>src_buffer</i>. If <i>src_row_pitch</i> is 0, <i>src_row_pitch</i> is computed as <i>region</i>[0].</p>
<p><i>src_slice_pitch</i></p>
<p>The length of each 2D slice in bytes to be used for the memory region associated with <i>src_buffer</i>. If <i>src_slice_pitch</i> is 0, <i>src_slice_pitch</i> is computed as <i>region</i>[1] * <i>src_row_pitch</i>.</p>
<p><i>dst_row_pitch</i></p>
<p>The length of each row in bytes to be used for the memory region associated with <i>dst_buffer</i>. If <i>dst_row_pitch</i> is 0, <i>dst_row_pitch</i> is computed as <i>region</i>[0].</p>
<p><i>dst_slice_pitch</i></p>
<p>The length of each 2D slice in bytes to be used for the memory region associated with <i>dst_buffer</i>. If <i>dst_slice_pitch</i> is 0, <i>dst_slice_pitch</i> is computed as <i>region</i>[1] * <i>dst_row_pitch</i>.</p>
<p><i> event_wait_list </i>, <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular copy command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. <b>clEnqueueBarrierWithWaitList</b>(3clc) can be used instead. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p><b>clEnqueueCopyBufferRect</b>enqueues a command to copy a 2D or 3D rectangular region from the buffer object identified by <i>src_buffer</i> to a 2D or 3D region in the buffer object identified by <i>dst_buffer</i>. Copying begins at the source offset and destination offset which are computed as described in the description for <i>src_origin</i> and <i>dst_origin</i>.</p>
<p>Each byte of the region's width is copied from the source offset to the destination offset. After copying each width, the source and destination offsets are incremented by their respective source and destination row pitches. After copying each 2D rectangle, the source and destination offsets are incremented by their respective source and destination slice pitches.</p>
<p>NOTE: If <i>src_buffer</i> and <i>dst_buffer</i> are the same buffer object, <i>src_row_pitch</i> must equal <i>dst_row_pitch</i> and <i>src_slice_pitch</i> must equal <i>dst_slice_pitch</i>.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i>, <i>src_buffer</i>, and <i>dst_buffer</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>src_buffer</i> and <i>dst_buffer</i> are not valid buffer objects.</p>

<p>•CL_INVALID_VALUE if (<i>src_offset</i>, <i>region</i>) or (<i>dst_offset</i>, <i>region</i>) require accessing elements outside the <i>src_buffer</i> and <i>dst_buffer</i> objects respectively.</p>

<p>•CL_INVALID_VALUE if any <i>region</i> array element is 0.</p>

<p>•CL_INVALID_VALUE if <i>src_row_pitch</i> is not 0 and is less than <i>region</i>[0].</p>

<p>•CL_INVALID_VALUE if <i>dst_row_pitch</i> is not 0 and is less than <i>region</i>[0].</p>

<p>•CL_INVALID_VALUE if <i>src_slice_pitch</i> is not 0 and is less than <i>region</i>[1] * <i>src_row_pitch</i> or if <i>src_slice_pitch</i> is not 0 and is not a multiple of <i>src_row_pitch</i>.</p>

<p>•CL_INVALID_VALUE if <i>dst_slice_pitch</i> is not 0 and is less than <i>region</i>[1] * <i>dst_row_pitch</i> or if <i>dst_slice_pitch</i> is not 0 and is not a multiple of <i>dst_row_pitch</i>.</p>

<p>•CL_INVALID_VALUE if <i>src_buffer</i> and <i>dst_buffer</i> are the same buffer object and <i>src_slice_pitch</i> is not equal to <i>dst_slice_pitch</i> and <i>src_row_pitch</i> is not equal to <i>dst_row_pitch</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> is &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MEM_COPY_OVERLAP if <i>src_buffer</i> and <i>dst_buffer</i> are the same buffer object and the source and destination regions overlap or if <i>src_buffer</i> and <i>dst_buffer</i> are different sub-buffers of the same associated buffer object and they overlap. Refer to Appendix E in the OpenCL specification for details on how to determine if source and destination regions overlap.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>src_buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>dst_buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>src_buffer</i> or <i>dst_buffer</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc), <b>clEnqueueCopyBuffer</b>(3clc), <b>clCreateBuffer</b>(3clc), <b>clCreateSubBuffer</b>(3clc), <b>clEnqueueCopyBufferToImage</b>(3clc), <b>clEnqueueCopyImageToBuffer</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 81, section 5.2.2 - Reading, Writing and Copying Buffer Objects</p>
