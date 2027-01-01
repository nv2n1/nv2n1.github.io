---
title: "clSetUserEventStatus(3)"
name: "clsetusereventstatus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clsetusereventstatus/"
description: "clSetUserEventStatus – Sets the execution status of a user event object."
---

<p>clSetUserEventStatus – Sets the execution status of a user event object.</p> <h2></h2>
<p><b>cl_int clSetUserEventStatus(cl_event </b><i>event</i><b>, cl_int </b><i>execution_status</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>event</i></p>
<p>A user event object created using <b>clCreateUserEvent</b>(3clc).</p>
<p><i>execution_status</i></p>
<p>Specifies the new execution status to be set and can be <b>CL_COMPLETE</b> or a negative integer value to indicate an error. A negative integer value causes all enqueued commands that wait on this user event to be terminated. <b>clSetUserEventStatus</b> can only be called once to change the execution status of <i>event</i>.</p> <h2>NOTES</h2>
<p>Enqueued commands that specify user events in the <i>event_wait_list</i> argument of <b>clEnqueue***</b> commands must ensure that the status of these user events being waited on are set using <b>clSetUserEventStatus</b> before any OpenCL APIs that release OpenCL objects except for event objects are called; otherwise the behavior is undefined.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function was executed successfully. Otherwise, it returns one of the following errors</p>

<p>•CL_INVALID_EVENT if <i>event</i> is not a valid user event.</p>

<p>•CL_INVALID_VALUE if the <i>execution_status</i> is not <b>CL_COMPLETE</b> or a negative integer value.</p>

<p>•CL_INVALID_OPERATION if the <i>execution_status</i> for <i>event</i> has already been changed by a previous call to <b>clSetUserEventStatus</b>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h3>Example</h3>
<p>For example, the following code sequence will result in undefined behavior of <b>clReleaseMemObject</b>(3clc).</p>
<table> <tr> <td>ev1 = clCreateUserEvent(ctx, NULL); clEnqueueWriteBuffer(cq, buf1, CL_FALSE, ..., 1, &amp;ev1, NULL; clEnqueueWriteBuffer(cq, buf2, CL_FALSE,...); clReleaseMemObject(buf2); clSetUserEventStatus(ev1, CL_COMPLETE);</td> </tr>
</table>

<p>The following code sequence, however, works correctly.</p>
<table> <tr> <td>ev1 = clCreateUserEvent(ctx, NULL); clEnqueueWriteBuffer(cq, buf1, CL_FALSE, ..., 1, &amp;ev1, NULL; clEnqueueWriteBuffer(cq, buf2, CL_FALSE,...); clSetUserEventStatus(ev1, CL_COMPLETE); clReleaseMemObject(buf2);</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateUserEvent</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 178, section 5.9 - Event Objects</p>
