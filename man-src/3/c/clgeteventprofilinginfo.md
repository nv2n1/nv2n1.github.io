---
title: "clGetEventProfilingInfo(3)"
name: "clgeteventprofilinginfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgeteventprofilinginfo/"
description: "clGetEventProfilingInfo – Returns profiling information for the command associated with event if profiling is enabled."
---

<p>clGetEventProfilingInfo – Returns profiling information for the command associated with event if profiling is enabled.</p> <h2></h2>
<p><b>cl_int clGetEventProfilingInfo(cl_event </b><i>event</i><b>, cl_profiling_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>event</i></p>
<p>Specifies the event object.</p>
<p><i>param_name</i></p>
<p>Specifies the profiling data to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetEventProfilingInfo</b> is described in the table of parameter queries below.</p>
<p><i>param_value_size</i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table below.</p>
<p><i>param_value</i></p>
<p>A pointer to memory where the appropriate result being queried is returned. if <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value_size_ret</i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p>

<p>The following is a table of <b>clGetEventProfilingInfo</b> parameter queries</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_profiling_info</b></td> <td><b>Return Type</b></td> <td><b>Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_PROFILING_COMMAND_QUEUED</b></td> <td>cl_ulong</td> <td>A 64-bit value that describes the current device time counter in nanoseconds when the command identified by <i>event</i> is enqueued in a command-queue by the host.</td> </tr> <tr> <td><b>CL_PROFILING_COMMAND_SUBMIT</b></td> <td>cl_ulong</td> <td>A 64-bit value that describes the current device time counter in nanoseconds when the command identified by <i>event</i> that has been enqueued is submitted by the host to the device associated with the command-queue.</td> </tr> <tr> <td><b>CL_PROFILING_COMMAND_START</b></td> <td>cl_ulong</td> <td>A 64-bit value that describes the current device time counter in nanoseconds when the command identified by <i>event</i> starts execution on the device.</td> </tr> <tr> <td><b>CL_PROFILING_COMMAND_END</b></td> <td>cl_ulong</td> <td>A 64-bit value that describes the current device time counter in nanoseconds when the command identified by <i>event</i> has finished execution on the device.</td> </tr>
</table>
 <h2>NOTES</h2>
<p>The unsigned 64-bit values returned can be used to measure the time in nano-seconds consumed by OpenCL commands.</p>
<p>OpenCL devices are required to correctly track time across changes in device frequency and power states. The <b>CL_DEVICE_PROFILING_TIMER_RESOLUTION</b> specifies the resolution of the timer i.e. the number of nanoseconds elapsed before the timer is incremented.</p>
<p>Event objects can be used to capture profiling information that measure execution time of a command. Profiling of OpenCL commands can be enabled either by using a command-queue created with <b>CL_QUEUE_PROFILING_ENABLE</b> flag set in <i>properties</i> argument to <b>clCreateCommandQueue</b>(3clc).</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully and the profiling information has been recorded. Otherwise, it returns one of the following errors:</p>

<p>•CL_PROFILING_INFO_NOT_AVAILABLE if the <b>CL_QUEUE_PROFILING_ENABLE</b> flag is not set for the command-queue, if the execution status of the command identified by <i>event</i> is not <b>CL_COMPLETE</b> or if <i>event</i> is a user event object.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the above table and <i>param_value</i> is not NULL.</p>

<p>•CL_INVALID_EVENT if <i>event</i> is a not a valid event object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateCommandQueue</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 190, section 5.12 - Profiling Operations on Memory Objects and Kernels</p>
