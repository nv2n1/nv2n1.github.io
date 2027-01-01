---
title: "clRetainEvent(3)"
name: "clretainevent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clretainevent/"
description: "clRetainEvent – Increments the event reference count."
---

<p>clRetainEvent – Increments the event reference count.</p> <h2></h2>
<p><b>cl_int clRetainEvent(cl_event </b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>event</i></p>
<p>Event object being retained.</p> <h2>NOTES</h2>
<p>The OpenCL commands that return an event perform an implicit retain.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function executed successfully, or one of the errors below:</p>

<p>•CL_INVALID_EVENT if <i>event</i> is not a valid event object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetEventInfo</b>(3clc), <b>clReleaseEvent</b>(3clc), <b>clWaitForEvents</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 184, section 5.9 - Event Objects</p>
