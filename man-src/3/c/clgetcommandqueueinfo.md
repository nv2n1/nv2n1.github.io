---
title: "clGetCommandQueueInfo(3)"
name: "clgetcommandqueueinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetcommandqueueinfo/"
description: "clGetCommandQueueInfo – Query information about a command-queue."
---

<p>clGetCommandQueueInfo – Query information about a command-queue.</p> <h2></h2>
<p><b>cl_int clGetCommandQueueInfo(cl_command_queue </b><i>command_queue</i><b>, cl_command_queue_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>command_queue</i></p>
<p>Specifies the command-queue being queried.</p>
<p><i>param_name</i></p>
<p>Specifies the information to query.</p>
<p><i>param_value_size</i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table below. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value</i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value_size_ret</i></p>
<p>Returns the actual size in bytes of data being queried by <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored</p>

<p>The list of supported <i>param_name</i> values and the information returned in <i>param_value</i> by <b>clGetCommandQueueInfo</b> is described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_command_queue_info</b></td> <td><b>Return Type and Information returned in param_value</b></td> </tr> <tr> <td><b>CL_QUEUE_CONTEXT</b></td> <td>Return type: <b>cl_context</b> Return the context specified when the command-queue is created.</td> </tr> <tr> <td><b>CL_QUEUE_DEVICE</b></td> <td>Return type: <b>cl_device_id</b> Return the device specified when the command-queue is created.</td> </tr> <tr> <td><b>CL_QUEUE_REFERENCE_COUNT</b></td> <td>Return type: <b>cl_uint</b> Return the command-queue reference count. <b>CL_QUEUE_REFERENCE_COUNT</b> should be considered immediately stale. It is unsuitable for general use in applications. This feature is provided for identifying memory leaks.</td> </tr> <tr> <td><b>CL_QUEUE_PROPERTIES</b></td> <td>Return type: <b>cl_command_queue_properties</b> Return the currently specified properties for the command-queue. These properties are specified by the <i>properties</i> argument in <b>clCreateCommandQueue</b>(3clc).</td> </tr>
</table>
 <h2>NOTES</h2>
<p>It is possible that a device(s) becomes unavailable after a context and command-queues that use this device(s) have been created and commands have been queued to command-queues. In this case the behavior of OpenCL API calls that use this context (and command-queues) are considered to be implementation-defined. The user callback function, if specified, when the context is created can be used to record appropriate information in the <i>errinfo</i>, <i>private_info</i> arguments passed to the callback function when the device becomes unavailable.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns the following:</p>

<p>• Returns CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>• Returns CL_INVALID_VALUE if <i>param_name</i> is not one of the supported values or if size in bytes specified by <i>param_value_size</i> is less than size of return type and <i>param_value</i> is not a NULL value.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateCommandQueue</b>(3clc), <b>clReleaseCommandQueue</b>(3clc), <b>clRetainCommandQueue</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 63, section 5.1 - Command Queues</p>
