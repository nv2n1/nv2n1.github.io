---
title: "clEnqueueAcquireGLObjects(3)"
name: "clenqueueacquireglobjects"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueueacquireglobjects/"
description: "clEnqueueAcquireGLObjects – Acquire OpenCL memory objects that have been created from OpenGL objects."
---

<p>clEnqueueAcquireGLObjects – Acquire OpenCL memory objects that have been created from OpenGL objects.</p> <h2></h2>
<p><b>cl_int clEnqueueAcquireGLObjects(cl_command_queue </b><i>command_queue</i><b>, cl_uint </b><i>num_objects</i><b>, const cl_mem *</b><i>mem_objects</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> </i><i></i><i> command_queue </i></p>
<p>A valid command-queue. All devices used to create the OpenCL context associated with <i>command_queue</i> must support acquiring shared CL/GL objects. This constraint is enforced at context creation time.</p>
<p><i> </i><i></i><i> num_objects </i></p>
<p>The number of memory objects to be acquired in <i>mem_objects</i>.</p>
<p><i> </i><i></i><i> mem_objects </i></p>
<p>A pointer to a list of CL memory objects that correspond to GL objects.</p>
<p><i> </i><i></i><i> event_wait_list </i>, <i> </i><i></i><i> num_events_in_wait_list </i></p> <p>and Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points.</p> <p><i> </i><i></i><i> event </i></p>
<p>Returns an event object that identifies this command and can be used to query or queue a wait for the command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array</p><p>If the <b>cl_khr_gl_sharing</b>(3clc) extension is supported, if an OpenGL context is bound to the current thread, then any OpenGL commands which</p>

<p>• affect or access the contents of a memory object listed in the <i>mem_objects</i> list, and</p>

<p>• were issued on that OpenGL context prior to the call to <b>clEnqueueAcquireGLObjects</b>.RE</p><p>will complete before execution of any OpenCL commands following the <b>clEnqueueAcquireGLObjects</b> which affect or access any of those memory objects. If a non-NULL event object is returned, it will report completion only after completion of such OpenGL commands.</p> <h2>DESCRIPTION</h2>
<p>These objects need to be acquired before they can be used by any OpenCL commands queued to a command-queue. The OpenGL objects are acquired by the OpenCL context associated with <i>command_queue</i> and can therefore be used by all command-queues associated with the OpenCL context.</p> <h2>NOTES</h2>
<p>In order to ensure data integrity, the application is responsible for synchronizing access to shared CL/GL objects by their respective APIs. Failure to provide such synchronization may result in race conditions and other undefined behavior including non-portability between implementations.</p>
<p>Prior to calling <b>clEnqueueAcquireGLObjects</b>, the application must ensure that any pending GL operations which access the objects specified in <i>mem_objects</i> have completed. This may be accomplished portably by issuing and waiting for completion of a <b>glFinish</b> command on all GL contexts with pending references to these objects. Implementations may offer more efficient synchronization methods; for example on some platforms calling <b>glFlush</b> may be sufficient, or synchronization may be implicit within a thread, or there may be vendor-specific extensions that enable placing a fence in the GL command stream and waiting for completion of that fence in the CL command queue. Note that no synchronization methods other than <b>glFinish</b> are portable between OpenGL implementations at this time.</p>
<p>Similarly, after calling <b>clEnqueueReleaseGLObjects</b>, the application is responsible for ensuring that any pending OpenCL operations which access the objects specified in <i>mem_objects</i> have completed prior to executing subsequent GL commands which reference these objects. This may be accomplished portably by calling <b>clWaitForEvents</b>(3clc) with the event object returned by <b>clEnqueueReleaseGLObjects</b>, or by calling <b>clFinish</b>(3clc). As above, some implementations may offer more efficient methods.</p>
<p>The application is responsible for maintaining the proper order of operations if the CL and GL contexts are in separate threads.</p>
<p>If a GL context is bound to a thread other than the one in which <b>clEnqueueReleaseGLObjects</b> is called, changes to any of the objects in <i>mem_objects</i> may not be visible to that context without additional steps being taken by the application. For an OpenGL 3.1 (or later) context, the requirements are described in Appendix D (&quot;Shared Objects and Multiple Contexts&quot;) of the OpenGL 3.1 Specification. For prior versions of OpenGL, the requirements are implementation-dependent.</p>
<p>Attempting to access the data store of an OpenGL object after it has been acquired by OpenCL and before it has been released will result in undefined behavior. Similarly, attempting to access a shared CL/GL object from OpenCL before it has been acquired by the OpenCL command queue, or after it has been released, will result in undefined behavior.</p>
<p>If the <b>cl_khr_gl_event</b>(3clc) extension is supported, then the OpenCL implementation will ensure that any such pending OpenGL operations are complete for an OpenGL context bound to the same thread as the OpenCL context. This is referred to as implicit synchronization.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. If <i>num_objects</i> is 0 and <i>mem_objects</i> is NULL the function does nothing and returns CL_SUCCESS. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>num_objects</i> is zero and <i>mem_objects</i> is not a NULL value or if <i>num_objects</i> &gt; 0 and <i>mem_objects</i> is NULL.</p>

<p>•CL_INVALID_MEM_OBJECT if memory objects in <i>mem_objects</i> are not valid OpenCL memory objects.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if context associated with <i>command_queue</i> was not created from an OpenGL context.</p>

<p>•CL_INVALID_GL_OBJECT if memory objects in <i>mem_objects</i> have not been created from a GL object(s).</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_gl_sharing</b>(3clc), <b>clEnqueueReleaseGLObjects</b>(3clc), <b>cl_khr_gl_event</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 56, section 9.7.6 - Sharing memory objects that map to GL objects...</p>
