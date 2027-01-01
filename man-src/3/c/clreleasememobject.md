---
title: "clReleaseMemObject(3)"
name: "clreleasememobject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clreleasememobject/"
description: "clReleaseMemObject – Decrements the memory object reference count."
---

<p>clReleaseMemObject – Decrements the memory object reference count.</p> <h2></h2>
<p><b>cl_int clReleaseMemObject(cl_mem </b><i>memobj</i><b>);</b></p> <h2>NOTES</h2>
<p>After the <i>memobj</i> reference count becomes zero and commands queued for execution on a command-queue(s) that use <i>memobj</i> have finished, the memory object is deleted. If <i>memobj</i> is a buffer object, <i>memobj</i> cannot be deleted until all sub-buffer objects associated with <i>memobj</i> are deleted.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_MEM_OBJECT if <i>memobj</i> is a not a valid memory object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateBuffer</b>(3clc), <b>clEnqueueCopyBuffer</b>(3clc), <b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clRetainMemObject</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 118, section 5.4.1 - Retaining and Releasing Memory Objects</p>
