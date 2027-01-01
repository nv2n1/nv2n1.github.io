---
title: "clFinish(3)"
name: "clfinish"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clfinish/"
description: "clFinish – Blocks until all previously queued OpenCL commands in a command-queue are issued to the associated device and have completed."
---

<p>clFinish – Blocks until all previously queued OpenCL commands in a command-queue are issued to the associated device and have completed.</p> <h2></h2>
<p><b>cl_int clFinish(cl_command_queue </b><i>command_queue</i><b>);</b></p> <h2>NOTES</h2>
<p>Blocks until all previously queued OpenCL commands in <i>command_queue</i> are issued to the associated device and have completed.</p>
<p><b>clFinish</b> does not return until all previously queued commands in <i>command_queue</i> have been processed and completed. <b>clFinish</b> is also a synchronization point.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function call was executed successfully. Otherwise, it returns one of the following:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clFlush</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 193, section 5.13 - Flush and Finish</p>
