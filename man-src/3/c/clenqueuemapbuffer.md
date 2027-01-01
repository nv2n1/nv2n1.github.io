---
title: "clEnqueueMapBuffer(3)"
name: "clenqueuemapbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuemapbuffer/"
description: "clEnqueueMapBuffer – Enqueues a command to map a region of the buffer object given by buffer into the host address space and returns a pointer to this mapped region."
---

<p>clEnqueueMapBuffer – Enqueues a command to map a region of the buffer object given by buffer into the host address space and returns a pointer to this mapped region.</p> <h2></h2>
<p><b>void * clEnqueueMapBuffer(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>buffer</i><b>, cl_bool </b><i>blocking_map</i><b>, cl_map_flags </b><i>map_flags</i><b>, size_t </b><i>offset</i><b>, size_t </b><i>size</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>Must be a valid command-queue.</p>
<p><i> blocking_map </i></p>
<p>Indicates if the map operation is <i>blocking</i> or <i>non-blocking</i>.</p><p>If <i>blocking_map</i> is <b>CL_TRUE</b>, <b>clEnqueueMapBuffer</b> does not return until the specified region in <i>buffer</i> is mapped into the host address space and the application can access the contents of the mapped region using the pointer returned by <b>clEnqueueMapBuffer</b>.</p>
<p>If <i>blocking_map</i> is <b>CL_FALSE</b> i.e. map operation is non-blocking, the pointer to the mapped region returned by <b>clEnqueueMapBuffer</b> cannot be used until the map command has completed. The <i>event</i> argument returns an event object which can be used to query the execution status of the map command. When the map command is completed, the application can access the contents of the mapped region using the pointer returned by <b>clEnqueueMapBuffer</b>.</p> <p><i>map_flags</i></p>
<p>A bit-bield with the following supported values.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_map_flags</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_MAP_READ</b></td> <td>This flag specifies that the region being mapped in the memory object is being mapped for reading. The pointer returned by <b>clEnqueueMapBuffer</b> or <b>clEnqueueMapImage</b>(3clc) is guaranteed to contain the latest bits in the region being mapped when the <b>clEnqueueMapBuffer</b> or <b>clEnqueueMapImage</b>(3clc) command has completed.</td> </tr> <tr> <td><b>CL_MAP_WRITE</b></td> <td>This flag specifies that the region being mapped in the memory object is being mapped for writing. The pointer returned by <b>clEnqueueMapBuffer</b> or <b>clEnqueueMapImage</b>(3clc) is guaranteed to contain the latest bits in the region being mapped when the <b>clEnqueueMapBuffer</b> or <b>clEnqueueMapImage</b>(3clc) command has completed.</td> </tr> <tr> <td><b>CL_MAP_WRITE_INVALIDATE_REGION</b></td> <td>This flag specifies that the region being mapped in the memory object is being mapped for writing. The contents of the region being mapped are to be discarded. This is typically the case when the region being mapped is overwritten by the host. This flag allows the implementation to no longer guarantee that the pointer returned by <b>clEnqueueMapBuffer</b> or <b>clEnqueueMapImage</b>(3clc) contains the latest bits in the region being mapped which can be a significant performance enhancement. <b>CL_MAP_READ</b> or <b>CL_MAP_WRITE</b> and <b> CL_MAP_WRITE_INVALIDATE_REGION</b> are mutually exclusive.</td> </tr>
</table>
 <p><i> buffer </i></p>
<p>A valid buffer object. The OpenCL context associated with <i>command_queue</i> and <i>buffer</i> must be the same.</p>
<p><i> offset, </i> <i> size </i></p>
<p>The offset in bytes and the size of the region in the buffer object that is being mapped.</p>
<p><i> event_wait_list, </i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular copy command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>The returned pointer maps a region starting at <i>offset</i> and is at least <i>size</i> bytes in size. The result of a memory access outside this region is undefined.</p>
<p>If the buffer object is created with <b>CL_MEM_USE_HOST_PTR</b> set in <i>mem_flags</i>, the following will be true:</p>

<p>• The <i>host_ptr</i> specified in <b>clCreateBuffer</b>(3clc) is guaranteed to contain the latest bits in the region being mapped when the <b>clEnqueueMapBuffer</b> command has completed.</p>

<p>• The pointer value returned by <b>clEnqueueMapBuffer</b> will be derived from the <i>host_ptr</i> specified when the buffer object is created.</p>
<p>Mapped buffer objects are unmapped using <b>clEnqueueUnmapMemObject</b>(3clc).</p>
<p><b>clEnqueueMapBuffer</b> and <b>clEnqueueMapImage</b>(3clc) increment the mapped count of the memory object. The initial mapped count value of a memory object is zero. Multiple calls to <b>clEnqueueMapBuffer</b> or <b>clEnqueueMapImage</b>(3clc) on the same memory object will increment this mapped count by appropriate number of calls. <b>clEnqueueUnmapMemObject</b>(3clc) decrements the mapped count of the memory object.</p>
<p><b>clEnqueueMapBuffer</b> and <b>clEnqueueMapImage</b>(3clc) act as synchronization points for a region of the buffer object being mapped.</p> <h2>ERRORS</h2>
<p><b>clEnqueueMapBuffer</b> will return a pointer to the mapped region if the function is executed successfully. The <i>errcode_ret</i> is set to CL_SUCCESS.</p>
<p>A NULL pointer is returned otherwise with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>image</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>image</i> is not a valid image object.</p>

<p>•CL_INVALID_VALUE if region being mapped given by (<i>offset</i>, <i>size</i>) is out of bounds or if <i>size</i> is 0 or values specified in <i>map_flags</i> are not valid.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_MAP_FAILURE if there is a failure to map the requested region into the host address space. This error cannot occur for image objects created with <b>CL_MEM_USE_HOST_PTR</b> or <b>CL_MEM_ALLOC_HOST_PTR</b>.</p>

<p>•CL_EXEC_STATUS_ERROR_FOR_EVENTS_IN_WAIT_LIST if the map operation is blocking and the execution status of any of the events in <i>event_wait_list</i> is a negative integer value.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>buffer</i>.</p>

<p>•CL_INVALID_OPERATION if <i>buffer</i> has been created with <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_NO_ACCESS</b> and <b>CL_MAP_READ</b> is set in <i>map_flags</i> or if <i>buffer</i> has been created with <b>CL_MEM_HOST_READ_ONL</b> or <b>CL_MEM_HOST_NO_ACCESS</b> and <b>CL_MAP_WRITE</b> or <b>CL_MAP_WRITE_INVALIDATE_REGION</b> is set in <i>map_flags</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueMapImage</b>(3clc), <b>clEnqueueUnmapMemObject</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 86, section 5.2.3 - Mapping Buffer Objects</p>
