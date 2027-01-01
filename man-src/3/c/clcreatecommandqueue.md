---
title: "clCreateCommandQueue(3)"
name: "clcreatecommandqueue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatecommandqueue/"
description: "clCreateCommandQueue – Create a command-queue on a specific device."
---

<p>clCreateCommandQueue – Create a command-queue on a specific device.</p> <h2></h2>
<p><b>cl_command_queue clCreateCommandQueue(cl_context </b><i>context</i><b>, cl_device_id </b><i>device</i><b>, cl_command_queue_properties </b><i>properties</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>context</i></p>
<p>Must be a valid OpenCL context.</p>
<p><i>device</i></p>
<p>Must be a device associated with <i>context</i>. It can either be in the list of devices specified when <i>context</i> is created using <b>clCreateContext</b>(3clc) or have the same device type as the device type specified when the <i>context</i> is created using <b>clCreateContextFromType</b>(3clc).</p>
<p><i>properties</i></p>
<p>Specifies a list of properties for the command-queue. This is a bit-field described in the table below. Only command-queue properties specified in the table below can be set in <i>properties</i>; otherwise the value specified in <i>properties</i> is considered to be not valid.</p><table border="1" style="border-style: solid;"> <tr> <td><b>Command-Queue Properties</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_QUEUE_OUT_OF_ORDER_EXEC_MODE_ENABLE</b></td> <td>Determines whether the commands queued in the command-queue are executed in-order or out-of-order. If set, the commands in the command-queue are executed out-of-order. Otherwise, commands are executed in-order. See note below for more information.</td> </tr> <tr> <td><b>CL_QUEUE_PROFILING_ENABLE</b></td> <td>Enable or disable profiling of commands in the command-queue. If set, the profiling of commands is enabled. Otherwise profiling of commands is disabled. See <b>clGetEventProfilingInfo</b>(3clc) for more information.</td> </tr>
</table>
 <p><i>errcode_ret</i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is <b>NULL</b>, no error code is returned.</p> <h2>NOTES</h2>
<p>OpenCL objects such as memory, program and kernel objects are created using a context. Operations on these objects are performed using a command-queue. The command-queue can be used to queue a set of operations (referred to as commands) in order. Having multiple command-queues allows applications to queue multiple independent commands without requiring synchronization. Note that this should work as long as these objects are not being shared. Sharing of objects across multiple command-queues will require the application to perform appropriate synchronization. This is described in Appendix A of the specification. Out-of-order Execution of Kernels and Memory Object Commands.PP The OpenCL functions that are submitted to a command-queue are enqueued in the order the calls are made but can be configured to execute in-order or out-of-order. The <i>properties</i> argument in <b>clCreateCommandQueue</b> can be used to specify the execution order.</p>
<p>If the <b>CL_QUEUE_OUT_OF_ORDER_EXEC_MODE_ENABLE</b> property of a command-queue is not set, the commands enqueued to a command-queue execute in order. For example, if an application calls <b>clEnqueueNDRangeKernel</b>(3clc) to execute kernel A followed by a <b>clEnqueueNDRangeKernel</b>(3clc) to execute kernel B, the application can assume that kernel A finishes first and then kernel B is executed. If the memory objects output by kernel A are inputs to kernel B then kernel B will see the correct data in memory objects produced by execution of kernel A. If the <b>CL_QUEUE_OUT_OF_ORDER_EXEC_MODE_ENABLE</b> property of a commandqueue is set, then there is no guarantee that kernel A will finish before kernel B starts execution.</p>
<p>Applications can configure the commands enqueued to a command-queue to execute out-of-order by setting the <b>CL_QUEUE_OUT_OF_ORDER_EXEC_MODE_ENABLE</b> property of the command-queue. This can be specified when the command-queue is created. In out-of-order execution mode there is no guarantee that the enqueued commands will finish execution in the order they were queued. As there is no guarantee that kernels will be executed in order, that is based on when the <b>clEnqueueNDRangeKernel</b>(3clc) calls are made within a command-queue, it is therefore possible that an earlier <b>clEnqueueNDRangeKernel</b>(3clc) call to execute kernel A identified by event A may execute and/or finish later than a <b>clEnqueueNDRangeKernel</b>(3clc) call to execute kernel B which was called by the application at a later point in time. To guarantee a specific order of execution of kernels, a wait on a particular event (in this case event A) can be used. The wait for event A can be specified in the <i>event_wait_list</i> argument to <b>clEnqueueNDRangeKernel</b>(3clc) for kernel B.</p>
<p>In addition, a wait for events (<b>clEnqueueMarkerWithWaitList</b>(3clc)) or a barrier (<b>clEnqueueBarrierWithWaitList</b>(3clc)) command can be enqueued to the command-queue. The wait for events command ensures that previously enqueued commands identified by the list of events to wait for have finished before the next batch of commands is executed. The barrier command ensures that all previously enqueued commands in a command-queue have finished execution before the next batch of commands is executed.</p>
<p>Similarly, commands to read, write, copy or map memory objects that are enqueued after <b>clEnqueueNDRangeKernel</b>(3clc), <b>clEnqueueTask</b>(3clc) or <b>clEnqueueNativeKernel</b>(3clc) commands are not guaranteed to wait for kernels scheduled for execution to have completed (if the <b>CL_QUEUE_OUT_OF_ORDER_EXEC_MODE_ENABLE</b> property is set). To ensure correct ordering of commands, the event object returned by <b>clEnqueueNDRangeKernel</b>(3clc), clEnqueueTask or <b>clEnqueueNativeKernel</b>(3clc) can be used to enqueue a wait for event or a barrier command can be enqueued that must complete before reads or writes to the memory object(s) occur.</p> <h2>ERRORS</h2>
<p><b>clCreateCommandQueue</b> returns a valid non-zero command-queue and <i>errcode_ret</i> is set to CL_SUCCESS if the command-queue is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_DEVICE if <i>device</i> is not a valid device or is not associated with <i>context</i>.</p>

<p>•CL_INVALID_VALUE if values specified in <i>properties</i> are not valid.</p>

<p>•CL_INVALID_QUEUE_PROPERTIES if values specified in <i>properties</i> are valid but are not supported by the device.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetCommandQueueInfo</b>(3clc), <b>clReleaseCommandQueue</b>(3clc), <b>clRetainCommandQueue</b>(3clc), <b>clCreateContext</b>(3clc), <b>clCreateContextFromType</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 61, section 5.1 - Command Queues</p>
