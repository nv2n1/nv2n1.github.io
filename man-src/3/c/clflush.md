---
title: "clFlush(3)"
name: "clflush"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clflush/"
description: "clFlush – Issues all previously queued OpenCL commands in a command-queue to the device associated with the command-queue."
---

<p>clFlush – Issues all previously queued OpenCL commands in a command-queue to the device associated with the command-queue.</p> <h2></h2>
<p><b>cl_int clFlush(cl_command_queue </b><i>command_queue</i><b>);</b></p> <h2>NOTES</h2>
<p>Issues all previously queued OpenCL commands in <i>command_queue</i> to the device associated with <i>command_queue</i>.</p>
<p><b>clFlush</b> only guarantees that all queued commands to <i>command_queue</i> will eventually be submitted to the appropriate device There is no guarantee that they will be complete after <b>clFlush</b> returns.</p>
<p>Any blocking commands queued in a command-queue and <b>clReleaseCommandQueue</b>(3clc) perform an implicit flush of the command-queue. These blocking commands are <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueReadBufferRect</b>(3clc), or <b>clEnqueueReadImage</b>(3clc) with <i>blocking_read</i> set to <b>CL_TRUE</b>; <b>clEnqueueWriteBuffer</b>(3clc), <b>clEnqueueWriteBufferRect</b>(3clc), or <b>clEnqueueWriteImage</b>(3clc) with <i>blocking_write</i> set to <b>CL_TRUE</b>; <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) with <i>blocking_map</i> set to <b>CL_TRUE</b>; or <b>clWaitForEvents</b>(3clc).</p>
<p>To use event objects that refer to commands enqueued in a command-queue as event objects to wait on by commands enqueued in a different command-queue, the application must call a <b>clFlush</b> or any blocking commands that perform an implicit flush of the command-queue where the commands that refer to these event objects are enqueued.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function call was executed successfully. Otherwise, it returns one of the following:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clFinish</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 193, section 5.13 - Flush and Finish</p>
