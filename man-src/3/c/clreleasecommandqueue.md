---
title: "clReleaseCommandQueue(3)"
name: "clreleasecommandqueue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clreleasecommandqueue/"
description: "clReleaseCommandQueue – Decrements the command_queue reference count."
---

<p>clReleaseCommandQueue – Decrements the command_queue reference count.</p> <h2></h2>
<p><b>cl_int clReleaseCommandQueue(cl_command_queue </b><i>command_queue</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>command_queue</i></p>
<p>Specifies the command-queue to release.</p> <h2>NOTES</h2>
<p>After the <i>command_queue</i> reference count becomes zero and all commands queued to <i>command_queue</i> have finished (e.g., kernel executions, memory object updates, etc.), the command-queue is deleted.</p>
<p><b>clReleaseCommandQueue</b> performs an implicit flush to issue any previously queued OpenCL commands in <i>command_queue</i>.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command queue.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateCommandQueue</b>(3clc), <b>clGetCommandQueueInfo</b>(3clc), <b>clRetainCommandQueue</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 63, section 5.1 - Command Queues</p>
