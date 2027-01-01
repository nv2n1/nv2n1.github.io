---
title: "clRetainCommandQueue(3)"
name: "clretaincommandqueue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clretaincommandqueue/"
description: "clRetainCommandQueue – Increments the command_queue reference count."
---

<p>clRetainCommandQueue – Increments the command_queue reference count.</p> <h2></h2>
<p><b>cl_int clRetainCommandQueue(cl_command_queue </b><i>command_queue</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>command_queue</i></p>
<p>Specifies the command-queue to retain.</p> <h2>NOTES</h2>
<p><b>clCreateCommandQueue</b>(3clc) performs an implicit retain. This is very helpful for 3rd party libraries, which typically get a command-queue passed to them by the application. However, it is possible that the application may delete the command-queue without informing the library. Allowing functions to attach to (i.e. retain) and release a command-queue solves the problem of a command-queue being used by a library no longer being valid.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function executed successfully, or one of the errors below:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateCommandQueue</b>(3clc), <b>clGetCommandQueueInfo</b>(3clc), <b>clReleaseCommandQueue</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 62, section 5.1 - Command Queues</p>
