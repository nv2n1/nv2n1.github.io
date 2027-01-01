---
title: "clReleaseEvent(3)"
name: "clreleaseevent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clreleaseevent/"
description: "clReleaseEvent – Decrements the event reference count."
---

<p>clReleaseEvent – Decrements the event reference count.</p> <h2></h2>
<p><b>cl_int clReleaseEvent(cl_event </b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>event</i></p>
<p>Event object being released.</p> <h2>NOTES</h2>
<p>Decrements the <i>event</i> reference count.</p>
<p>The event object is deleted once the reference count becomes zero, the specific command identified by this event has completed (or terminated) and there are no commands in the command-queues of a context that require a wait for this event to complete.</p>
<p>Developers should be careful when releasing their last reference count on events created by <b>clCreateUserEvent</b>(3clc) that have not yet been set to status of <b>CL_COMPLETE</b> or an error. If the user event was used in the <i>event_wait_list</i> argument passed to a <b>clEnqueue***</b> API or another application host thread is waiting for it in <b>clWaitForEvents</b>(3clc), those commands and host threads will continue to wait for the event status to reach <b>CL_COMPLETE</b> or error, even after the user has released the object. Since in this scenario the developer has released his last reference count to the user event, it would be in principle no longer valid for him to change the status of the event to unblock all the other machinery. As a result the waiting tasks will wait forever, and associated events, <b>cl_mem</b> objects, command queues and contexts are likely to leak. In-order command queues caught up in this deadlock may cease to do any work.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_EVENT if <i>event</i> is not a valid event object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetEventInfo</b>(3clc), <b>clRetainEvent</b>(3clc), <b>clWaitForEvents</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 185, section 5.9 - Event Objects</p>
