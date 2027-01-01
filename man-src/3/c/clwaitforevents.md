---
title: "clWaitForEvents(3)"
name: "clwaitforevents"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clwaitforevents/"
description: "clWaitForEvents – Waits on the host thread for commands identified by event objects to complete."
---

<p>clWaitForEvents – Waits on the host thread for commands identified by event objects to complete.</p> <h2></h2>
<p><b>cl_int clWaitForEvents(cl_uint </b><i>num_events</i><b>, const cl_event *</b><i>event_list</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>event_list</i></p>
<p>The events specified in <i>event_list</i> act as synchronization points.</p> <h2>NOTES</h2>
<p>Waits on the host thread for commands identified by event objects in <i>event_list</i> to complete. A command is considered complete if its execution status is <b>CL_COMPLETE</b> or a negative value. The events specified in <i>event_list</i> act as synchronization points.</p>
<p>If the <b>cl_khr_gl_event</b>(3clc) extension is enabled, event objects can also be used to reflect the status of an OpenGL sync object. The sync object in turn refers to a fence command executing in an OpenGL command stream. This provides another method of coordinating sharing of buffers and images between OpenGL and OpenCL.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the execution status of all events in <i>event_list</i> is CL_COMPLETE. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>num_events</i> is zero or <i>event_list</i> is NULL..</p>

<p>•CL_INVALID_CONTEXT if events specified in <i>event_list</i> do not belong to the same context.</p>

<p>•CL_INVALID_EVENT if event objects specified in <i>event_list</i> are not valid event objects.</p>

<p>•CL_EXEC_STATUS_ERROR_FOR_EVENTS_IN_WAIT_LIST if the execution status of any of the events in <i>event_list</i> is a negative integer value.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetEventInfo</b>(3clc), <b>clReleaseEvent</b>(3clc), <b>clRetainEvent</b>(3clc), <b>cl_khr_gl_event</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 179, section 5.9 - Event Objects</p>
