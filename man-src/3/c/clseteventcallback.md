---
title: "clSetEventCallback(3)"
name: "clseteventcallback"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clseteventcallback/"
description: "clSetEventCallback – Registers a user callback function for a specific command execution status."
---

<p>clSetEventCallback – Registers a user callback function for a specific command execution status.</p> <h2></h2>
<p><b>cl_int clSetEventCallback(cl_event </b><i>event</i><b>, cl_int </b><i>command_exec_callback_type</i><b>, void (CL_CALLBACK *</b><i>pfn_event_notify) (cl_event event, cl_int event_command_exec_status, void *user_data</i><b>), void *</b><i>user_data</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>event</i></p>
<p>A valid event object.</p>
<p><i>command_exec_callback_type</i></p>
<p>The command execution status for which the callback is registered. The command execution callback value for which a callback can be registered is <b>CL_SUBMITTED</b>, <b>CL_RUNNING</b>, or <b>CL_COMPLETE</b>. There is no guarantee that the callback functions registered for various execution status values for an event will be called in the exact order that the execution status of a command changes. Furthermore, it should be noted that receiving a call back for an event with a status other than <b>CL_COMPLETE</b>, in no way implies that the memory model or execution model as defined by the OpenCL specification has changed. For example, it is not valid to assume that a corresponding memory transfer has completed unless the event is in a state <b>CL_COMPLETE</b>.</p><p>The callback function registered for a <i>command_exec_callback_type</i> value of <b>CL_COMPLETE</b> will be called when the command has completed successfully or is abnormally terminated.</p> <p><i>pfn_event_notify</i></p>
<p>The event callback function that can be registered by the application. This callback function may be called asynchronously by the OpenCL implementation. It is the application's responsibility to ensure that the callback function is thread-safe. The parameters to this callback function are:</p>
<p>•<i>event</i> is the event object for which the callback function is invoked.</p>

<p>•<i>event_command_exec_status</i> represents the execution status of command for which this callback function is invoked. See the table of values for <i>param_value</i> for <b>clGetEventInfo</b>(3clc) for the command execution status values. If the callback is called as the result of the command associated with event being abnormally terminated, an appropriate error code for the error that caused the termination will be passed to <i>event_command_exec_status</i> instead.</p>

<p>•<i>user_data</i> is a pointer to user supplied data.</p> <p><i>user_data</i></p>
<p>Will be passed as the <i>user_data</i> argument when <i>pfn_notify</i> is called. <i>user_data</i> can be NULL.</p> <h2>NOTES</h2>
<p>The registered callback function will be called when the execution status of command associated with <i>event</i> changes to an execution status equal to or past the status specified by <i>command_exec_status</i>.</p>
<p>Each call to <b>clSetEventCallback</b> registers the specified user callback function on a callback stack associated with <i>event</i>. The order in which the registered user callback functions are called is undefined.</p>
<p>All callbacks registered for an event object must be called. All enqueued callbacks shall be called before the event object is destroyed. Callbacks must return promptly. The behavior of calling expensive system routines, OpenCL API calls to create contexts or command-queues, or blocking OpenCL operations from the following list below, in a callback is undefined.</p>

<p>•<b>clFinish</b>(3clc).RE</p>
<p>•<b>clWaitForEvents</b>(3clc).RE</p>
<p>• blocking calls to <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), and <b>clEnqueueWriteBufferRect</b>(3clc).RE</p>
<p>• blocking calls to <b>clEnqueueReadImage</b>(3clc) and <b>clEnqueueWriteImage</b>(3clc).RE</p>
<p>• blocking calls to <b>clEnqueueMapBuffer</b>(3clc) and <b>clEnqueueMapImage</b>(3clc).RE</p>
<p>• blocking calls to <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc), or <b>clLinkProgram</b>(3clc).</p>
<p>If an application needs to wait for completion of a routine from the above list in a callback, please use the non-blocking form of the function, and assign a completion callback to it to do the remainder of your work. Note that when a callback (or other code) enqueues commands to a command-queue, the commands are not required to begin execution until the queue is flushed. In standard usage, blocking enqueue calls serve this role by implicitly flushing the queue. Since blocking calls are not permitted in callbacks, those callbacks that enqueue commands on a command queue should either call <b>clFlush</b>(3clc) on the queue before returning or arrange for <b>clFlush</b>(3clc) to be called later on another thread.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_EVENT if <i>event</i> is not a valid event object.</p>

<p>•CL_INVALID_VALUE if <i>pfn_event_notify</i> is NULL or if <i>command_exec_callback_type</i> is not <b>CL_COMPLETE</b>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 183, section 5.9 - Event Objects</p>
