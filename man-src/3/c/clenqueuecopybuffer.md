---
title: "clEnqueueCopyBuffer(3)"
name: "clenqueuecopybuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuecopybuffer/"
description: "clEnqueueCopyBuffer – Enqueues a command to copy from one buffer object to another."
---

<p>clEnqueueCopyBuffer – Enqueues a command to copy from one buffer object to another.</p> <h2></h2>
<p><b>cl_int clEnqueueCopyBuffer(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>src_buffer</i><b>, cl_mem </b><i>dst_buffer</i><b>, size_t </b><i>src_offset</i><b>, size_t </b><i>dst_offset</i><b>, size_t </b><i>size</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>The command-queue in which the copy command will be queued. The OpenCL context associated with <i>command_queue</i>, <i>src_buffer</i>, and <i>dst_buffer</i> must be the same.</p>
<p><i> src_offset </i></p>
<p>The offset where to begin copying data from <i>src_buffer</i>.</p>
<p><i> dst_offset </i></p>
<p>The offset where to begin copying data into <i>dst_buffer</i>.</p>
<p><i>size</i></p>
<p>Refers to the size in bytes to copy.</p>
<p><i> event_wait_list </i>, <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular copy command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. <b>clEnqueueBarrierWithWaitList</b>(3clc) can be used instead. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i>, <i>src_buffer</i>, and <i>dst_buffer</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>src_buffer</i> and <i>dst_buffer</i> are not valid buffer objects.</p>

<p>•CL_INVALID_VALUE if <i>src_offset</i>, <i>dst_offset</i>, <i>size</i>, <i>src_offset</i> + <i>size</i>, or <i>dst_offset</i> + <i>size</i> require accessing elements outside the <i>src_buffer</i> and <i>dst_buffer</i> buffer objects respectively.</p>

<p>•CL_INVALID_VALUE if <i>size</i> is 0.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> is &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>src_buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with queue.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>dst_buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_MEM_COPY_OVERLAP if <i>src_buffer</i> and <i>dst_buffer</i> are the same buffer or subbuffer object and the source and destination regions overlap or if <i>src_buffer</i> and <i>dst_buffer</i> are different sub-buffers of the same associated buffer object and they overlap. The regions overlap if <i>src_offset</i> ≤ to <i>dst_offset</i> ≤ to <i>src_offset</i> + size - 1, or if <i>dst_offset</i> ≤ to <i>src_offset</i> ≤ to <i>dst_offset</i> + size - 1.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>src_buffer</i> or <i>dst_buffer</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clCreateBuffer</b>(3clc), <b>clCreateSubBuffer</b>(3clc), <b>clEnqueueCopyBufferToImage</b>(3clc), <b>clEnqueueCopyImageToBuffer</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 79, section 5.2.2 - Reading, Writing, Copying Buffer Objects</p>
