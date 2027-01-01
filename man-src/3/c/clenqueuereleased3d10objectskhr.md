---
title: "clEnqueueReleaseD3D10ObjectsKHR(3)"
name: "clenqueuereleased3d10objectskhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuereleased3d10objectskhr/"
description: "clEnqueueReleaseD3D10ObjectsKHR – Release OpenCL memory objects that have been created from Direct3D 10 resources."
---

<p>clEnqueueReleaseD3D10ObjectsKHR – Release OpenCL memory objects that have been created from Direct3D 10 resources.</p> <h2></h2>
<p><b>cl_int clEnqueueReleaseD3D10ObjectsKHR(cl_command_queue </b><i>command_queue</i><b>, cl_uint </b><i>num_objects</i><b>, const cl_mem *</b><i>mem_objects</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>num_objects</i></p>
<p>The number of memory objects to be released in <i>mem_objects</i>.</p>
<p><i>mem_objects</i></p>
<p>A pointer to a list of OpenCL memory objects that were created from Direct3D 10 resources.</p>
<p><i>num_events_in_wait_list</i>, <i>event_wait_list</i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event</i> returns an event object that identifies this particular command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>The Direct3D 10 objects are released by the OpenCL context associated with <i>command_queue</i>.</p>
<p>OpenCL memory objects created from Direct3D 10 resources which have been acquired by OpenCL must be released by OpenCL before they may be accessed by Direct3D 10. Accessing a Direct3D 10 resource while its corresponding OpenCL memory object is acquired is in error and will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>If <b>CL_CONTEXT_INTEROP_USER_SYNC</b> is not specified as <b>CL_TRUE</b> during context creation, <b>clEnqueueReleaseD3D10ObjectsKHR</b> provides the synchronization guarantee that any calls to Direct3D 10 calls involving the interop device(s) used in the OpenCL context made after the call to <b>clEnqueueReleaseD3D10ObjectsKHR</b> will not start executing until after all events in <i>event_wait_list</i> are complete and all work already submitted to <i>command_queue</i> completes execution. If the context was created with properties specifying <b>CL_CONTEXT_INTEROP_USER_SYNC</b> as <b>CL_TRUE</b>, the user is responsible for guaranteeing that any Direct3D 10 calls involving the interop device(s) used in the OpenCL context made after <b>clEnqueueReleaseD3D10ObjectsKHR</b> will not start executing until after event returned by <b>clEnqueueReleaseD3D10ObjectsKHR</b> reports completion.</p>
<p>General information about sharing memory objects with Direct3D 10 follows.</p>
<p>The goal of this extension is to provide interoperability between OpenCL and Direct3D 10. This is designed to function analogously to the OpenGL interoperability. If this extension is supported by an implementation, the string &quot;cl_khr_d3d10_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>As currently proposed, the interfaces for this extension would be provided in cl_d3d10.h.</p>
<p>This section discusses OpenCL functions that allow applications to use Direct3D 10 resources as OpenCL memory objects. This allows efficient sharing of data between OpenCL and Direct3D 10. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also Direct3D 10 resources. An OpenCL image object may be created from a Direct3D 10 texture resource. An OpenCL buffer object may be created from a Direct3D 10 buffer resource. OpenCL memory objects may be created from Direct3D 10 objects if and only if the OpenCL context has been created from a Direct3D 10 device. Lifetime of Shared Objects.PP An OpenCL memory object created from a Direct3D 10 resource remains valid as long as the corresponding Direct3D 10 resource has not been deleted. If the Direct3D 10 resource is deleted through the Direct3D 10 API, subsequent use of the OpenCL memory object will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p>
<p>The successful creation of a cl_context against a Direct3D 10 device specified via the context create parameter <b>CL_CONTEXT_D3D10_DEVICE_KHR</b> will increment the internal Direct3D reference count on the specified Direct3D 10 device. The internal Direct3D reference count on that Direct3D 10 device will be decremented when the OpenCL reference count on the returned OpenCL context drops to zero.</p>
<p>The OpenCL context and corresponding command-queues are dependent on the existence of the Direct3D 10 device from which the OpenCL context was created. If the Direct3D 10 device is deleted through the Direct3D 10 API, subsequent use of the OpenCL context will result in undefined behavior, including but not limited to possible OpenCL errors, data corruption, and program termination.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS returns CL_SUCCESS if the function is executed successfully. If &lt;<i>num_objects</i>&gt; is 0 and &lt;<i>mem_objects</i>&gt; is NULL then the function does nothing and returns CL_SUCCESS. Otherwise it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>num_objects</i> is zero and <i>mem_objects</i> is not a NULL value or if <i>num_objects</i> &gt; 0 and <i>mem_objects</i> is NULL.</p>

<p>•CL_INVALID_MEM_OBJECT if memory objects in <i>mem_objects</i> are not valid OpenCL memory objects or if memory objects in <i>mem_objects</i> have not been created from Direct3D 10 resources.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if context associated with <i>command_queue</i> was not created from an Direct3D 10 context.</p>

<p>•CL_D3D10_RESOURCE_NOT_ACQUIRED_KHR if memory objects in mem_objects have not previously been acquired using <b>clEnqueueAcquireD3D10ObjectsKHR</b>, or have been released using <b>clEnqueueReleaseD3D10ObjectsKHR</b> since the last time that they were acquired.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_event_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_event_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_d3d10_sharing</b>(3clc), <b>clGetDeviceIDsFromD3D10KHR</b>(3clc), <b>clCreateFromD3D10BufferKHR</b>(3clc), <b>clCreateFromD3D10Texture2DKHR</b>(3clc), <b>clCreateFromD3D10Texture3DKHR</b>(3clc), <b>clEnqueueAcquireD3D10ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 79, section 9.9.7.6 - Sharing memory objects created from...</p>
