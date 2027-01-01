---
title: "clGetEventInfo(3)"
name: "clgeteventinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgeteventinfo/"
description: "clGetEventInfo – Returns information about the event object."
---

<p>clGetEventInfo – Returns information about the event object.</p> <h2></h2>
<p><b>cl_int clGetEventInfo(cl_event </b><i>event</i><b>, cl_event_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> event </i></p>
<p>Specifies the event object being queried.</p>
<p><i>param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value_size </i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of the return type as described in the table below.</p>
<p><i>param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p>
<p><i>param_name </i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetEventInfo</b> is described in the table below:</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_event_info</b></td> <td><b>Return Type</b></td> <td><b>Information returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_EVENT_COMMAND_QUEUE</b></td> <td>cl_command_queue</td> <td>Return the command-queue associated with <i>event</i>. For user event objects, a NULL value is returned.</td> </tr> <tr> <td><b>CL_EVENT_CONTEXT</b></td> <td>cl_context</td> <td>Return the context associated with <i>event</i>.</td> </tr> <tr> <td><b>CL_EVENT_COMMAND_TYPE</b></td> <td>cl_command_type</td> <td>Return the command associated with <i>event</i>. Can be one of the following values: <b>CL_COMMAND_NDRANGE_KERNEL CL_COMMAND_TASK CL_COMMAND_NATIVE_KERNEL CL_COMMAND_READ_BUFFER CL_COMMAND_WRITE_BUFFER CL_COMMAND_COPY_BUFFER CL_COMMAND_READ_IMAGE CL_COMMAND_WRITE_IMAGE CL_COMMAND_COPY_IMAGE CL_COMMAND_COPY_BUFFER_TO_IMAGE CL_COMMAND_COPY_IMAGE_TO_BUFFER CL_COMMAND_MAP_BUFFER CL_COMMAND_MAP_IMAGE CL_COMMAND_UNMAP_MEM_OBJECT CL_COMMAND_MARKER CL_COMMAND_ACQUIRE_GL_OBJECTS CL_COMMAND_RELEASE_GL_OBJECTS CL_COMMAND_READ_BUFFER_RECT CL_COMMAND_WRITE_BUFFER_RECT CL_COMMAND_COPY_BUFFER_RECT CL_COMMAND_USER CL_COMMAND_BARRIER CL_COMMAND_MIGRATE_MEM_OBJECTS CL_COMMAND_FILL_BUFFER CL_COMMAND_FILL_IMAGE CL_COMMAND_GL_FENCE_SYNC_OBJECT_KHR</b> (if <b>cl_khr_gl_event</b>(3clc) is enabled) <b>CL_COMMAND_ACQUIRE_D3D10_OBJECTS_KHR</b> (if <b>cl_khr_d3d10_sharing</b>(3clc) is enabled) <b>CL_COMMAND_RELEASE_D3D10_OBJECTS_KHR</b> (if <b>cl_khr_d3d10_sharing</b>(3clc) is enabled) <b>CL_COMMAND_ACQUIRE_DX9_MEDIA_SURFACES_KHR</b> (if <b>cl_khr_dx9_media_sharing</b>(3clc) is enabled) <b>CL_COMMAND_RELEASE_DX9_MEDIA_SURFACES_KHR</b> (if <b>cl_khr_dx9_media_sharing</b>(3clc) is enabled) <b>CL_COMMAND_ACQUIRE_D3D11_OBJECTS_KHR</b> (if <b>cl_khr_d3d11_sharing</b>(3clc) is enabled) <b>CL_COMMAND_RELEASE_D3D11_OBJECTS_KHR</b> (if <b>cl_khr_d3d11_sharing</b>(3clc) is enabled) </td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>CL_EVENT_COMMAND_ EXECUTION_STATUS</b></td> <td>cl_int</td> <td>Return the execution status of the command identified by <i>event</i>. The valid values are: <b>CL_QUEUED</b> (command has been enqueued in the command-queue), <b>CL_SUBMITTED</b> (enqueued command has been submitted by the host to the device associated with the command-queue), <b>CL_RUNNING</b> (device is currently executing this command), <b>CL_COMPLETE</b> (the command has completed), or Error code given by a negative integer value. (command was abnormally terminated – this may be caused by a bad memory access etc.) These error codes come from the same set of error codes that are returned from the platform or runtime API calls as return values or <i>errcode_ret</i> values. The error code values are negative, and event state values are positive. The event state values are ordered from the largest value (<b>CL_QUEUED</b>) for the first or initial state to the smallest value (<b>CL_COMPLETE</b> or negative integer value) for the last or complete state. The value of <b>CL_COMPLETE</b> and <b>CL_SUCCESS</b> are the same.</td> </tr> <tr> <td><b>CL_EVENT_REFERENCE_COUNT</b></td> <td>cl_uint</td> <td>Return the <i>event</i> reference count. The reference count returned should be considered immediately stale. It is unsuitable for general use in applications. This feature is provided for identifying memory leaks.</td> </tr>
</table>
 <h2>NOTES</h2>
<p>Using <b>clGetEventInfo</b> to determine if a command identified by <i>event</i> has finished execution (i.e. <b>CL_EVENT_COMMAND_EXECUTION_STATUS</b> returns <b>CL_COMPLETE</b>) is not a synchronization point. There are no guarantees that the memory objects being modified by command associated with <i>event</i> will be visible to other enqueued commands.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function executed successfully, or one of the errors below:</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL.</p>

<p>•CL_INVALID_VALUE if information to query given in <i>param_name</i> cannot be queried for event.</p>

<p>•CL_INVALID_EVENT if <i>event</i> is not a valid <i>event</i> object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clReleaseEvent</b>(3clc), <b>clRetainEvent</b>(3clc), <b>clWaitForEvents</b>(3clc), <b>cl_khr_gl_event</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 180, section 5.9 - Event Objects</p>
