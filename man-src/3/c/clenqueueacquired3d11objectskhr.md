---
title: "clEnqueueAcquireD3D11ObjectsKHR(3)"
name: "clenqueueacquired3d11objectskhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueueacquired3d11objectskhr/"
description: "clEnqueueAcquireD3D11ObjectsKHR – Acquire OpenCL memory objects that have been created from Direct3D 11 resources"
---

<p>clEnqueueAcquireD3D11ObjectsKHR – Acquire OpenCL memory objects that have been created from Direct3D 11 resources</p> <h2></h2>
<p><b>cl_int clEnqueueAcquireD3D11ObjectsKHR(cl_command_queue </b><i>command_queue</i><b>, cl_uint </b><i>num_objects</i><b>, const cl_mem *</b><i>mem_objects</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>command_queue</i></p>
<p>A valid command-queue.</p>
<p><i>num_objects</i></p>
<p>The number of memory objects to be acquired in <i>mem_objects</i>.</p>
<p><i>mem_objects</i></p>
<p>A pointer to a list of OpenCL memory objects that were created from Direct3D 11 resources.</p>
<p><i>num_events_in_wait_list</i>, <i>event_wait_list</i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points.</p>
<p><i>event</i></p>
<p>Returns an event object that identifies this particular command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>The Direct3D 11 objects are acquired by the OpenCL context associated with <i>command-queue</i> and can therefore be used by all command-queues associated with the OpenCL context.</p>
<p>OpenCL memory objects created from Direct3D 11 resources must be acquired before they can be used by any OpenCL commands queued to a command-queue. If an OpenCL memory object created from a Direct3D 11 resource is used while it is not currently acquired by OpenCL, the call attempting to use that OpenCL memory object will return <b>CL_D3D11_RESOURCE_NOT_ACQUIRED_KHR</b>.</p>
<p>If <b>CL_CONTEXT_INTEROP_USER_SYNC</b> is not specified as <b>CL_TRUE</b> during context creation, <b>clEnqueueAcquireD3D11ObjectsKHR</b> provides the synchronization guarantee that any Direct3D 11 calls involving the interop device(s) used in the OpenCL context made before <b>clEnqueueAcquireD3D11ObjectsKHR</b> is called will complete executing before <i>event</i> reports completion and before the execution of any subsequent OpenCL work issued in <i>command_queue</i> begins. If the context was created with properties specifying <b>CL_CONTEXT_INTEROP_USER_SYNC</b> as <b>CL_TRUE</b>, the user is responsible for guaranteeing that any Direct3D 11 calls involving the interop device(s) used in the OpenCL context made before <b>clEnqueueAcquireD3D11ObjectsKHR</b> is called have completed before calling <b>clEnqueueAcquireD3D11ObjectsKHR</b>.</p>
<p>General information about sharing memory objects with Direct3D 11 follows.</p>
<p>The goal of this extension is to provide interoperability between OpenCL and Direct3D 11. This is designed to function analogously to the OpenGL interoperability. If this extension is supported by an implementation, the string <b>cl_khr_d3d11_sharing</b>(3clc) will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>As currently proposed the interfaces for this extension would be provided in cl_d3d11.h.</p>
<p>This section discusses OpenCL functions that allow applications to use Direct3D 11 resources as OpenCL memory objects. This allows efficient sharing of data between OpenCL and Direct3D 11. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also Direct3D 11 resources. An OpenCL image object may be created from a Direct3D 11 texture resource. An OpenCL buffer object may be created from a Direct3D 11 buffer resource. OpenCL memory objects may be created from Direct3D 11 objects if and only if the OpenCL context has been created from a Direct3D 11 device.</p>
<p>An OpenCL memory object created from a Direct3D 11 resource remains valid as long as the corresponding Direct3D 11 resource has not been deleted. If the Direct3D 11 resource is deleted through the Direct3D 11 API, subsequent use of the OpenCL memory object will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>The successful creation of a cl_context against a Direct3D 11 device specified via the context create parameter <b>CL_CONTEXT_D3D11_DEVICE_KHR</b> will increment the internal Direct3D reference count on the specified Direct3D 11 device. The internal Direct3D reference count on that Direct3D 11 device will be decremented when the OpenCL reference count on the returned OpenCL context drops to zero.</p>
<p>The OpenCL context and corresponding command-queues are dependent on the existence of the Direct3D 11 device from which the OpenCL context was created. If the Direct3D 11 device is deleted through the Direct3D 11 API, subsequent use of the OpenCL context will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>Properties of Direct3D 11 objects may be queried using <b>clGetMemObjectInfo</b>(3clc) and <b>clGetImageInfo</b>(3clc) with <i>param_name</i> <b>CL_MEM_D3D11_RESOURCE_KHR</b> and <b>CL_IMAGE_D3D11_SUBRESOURCE_KHR</b> as described for <b>clGetImageInfo</b>(3clc) and in the information below about accessing mapped regions of a memory object. Accessing mapped regions of a memory object.PP This section describes the behavior of OpenCL commands that access mapped regions of a memory object.</p>
<p>The contents of the region of a memory object and associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) mapped for writing (i.e. <b>CL_MAP_WRITE</b> or <b>CL_MAP_WRITE_INVALIDATE_REGION</b> is set in <i>map_flags</i> argument to <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc)) are considered to be undefined until this region is unmapped.</p>
<p>Multiple commands in command-queues can map a region or overlapping regions of a memory object and associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) for reading (i.e. <i>map_flags</i> = <b>CL_MAP_READ</b>). The contents of the regions of a memory object mapped for reading can also be read by kernels and other OpenCL commands (such as <b>clEnqueueCopyBuffer</b>(3clc)) executing on a device(s).</p>
<p>Mapping (and unmapping) overlapped regions in a memory object and/or associated memory objects (sub-buffer objects or 1D image buffer objects that overlap this region) for writing is an error and will result in <b>CL_INVALID_OPERATION</b> error returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc).</p>
<p>If a memory object is currently mapped for writing, the application must ensure that the memory object is unmapped before any enqueued kernels or commands that read from or write to this memory object or any of its associated memory objects (sub-buffer or 1D image buffer objects) or its parent object (if the memory object is a sub-buffer or 1D image buffer object) begin execution; otherwise the behavior is undefined.</p>
<p>If a memory object is currently mapped for reading, the application must ensure that the memory object is unmapped before any enqueued kernels or commands that write to this memory object or any of its associated memory objects (sub-buffer or 1D image buffer objects) or its parent object (if the memory object is a sub-buffer or 1D image buffer object) begin execution; otherwise the behavior is undefined.</p>
<p>Accessing the contents of the memory region referred to by the mapped pointer that has been unmapped is undefined.</p>
<p>The mapped pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) can be used as <i>ptr</i> argument value to <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc), <b>clEnqueueReadImage</b>(3clc), and <b>clEnqueueWriteImage</b>(3clc), provided the rules described above are adhered to.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS returns CL_SUCCESS if the function is executed successfully. If <i>num_objects</i> is 0 and <i>mem_objects</i> is NULL then the function does nothing and returns CL_SUCCESS. Otherwise it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>num_objects</i> is zero and <i>mem_objects</i> is not a NULL value or if <i>num_objects</i> &gt; 0 and <i>mem_objects</i> is NULL.</p>

<p>•CL_INVALID_MEM_OBJECT if memory objects in <i>mem_objects</i> are not valid OpenCL memory objects or if memory objects in <i>mem_objects</i> have not been created from Direct3D 11 resources.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if context associated with <i>command_queue</i> was not created from a Direct3D 11 context.</p>

<p>•CL_D3D11_RESOURCE_ALREADY_ACQUIRED_KHR if memory objects in <i>mem_objects</i> have previously been acquired using <b>clEnqueueAcquireD3D11ObjectsKHR</b> but have not been released using <b>clEnqueueReleaseD3D11ObjectsKHR</b>(3clc).</p>

<p>•CL_D3D11_RESOURCE_ALREADY_ACQUIRED_KHR when any of <i>mem_objects</i>are currently acquired by OpenCL.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_event_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_event_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_d3d11_sharing</b>(3clc), <b>clGetDeviceIDsFromD3D11KHR</b>(3clc), <b>clCreateFromD3D11BufferKHR</b>(3clc), <b>clCreateFromD3D11Texture2DKHR</b>(3clc), <b>clCreateFromD3D11Texture3DKHR</b>(3clc), <b>clEnqueueReleaseD3D11ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 108, section 9.11.7.6 - Sharing memory objects created from Direct3D 11...</p>
