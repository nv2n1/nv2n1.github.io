---
title: "clRetainContext(3)"
name: "clretaincontext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clretaincontext/"
description: "clRetainContext – Increment the context reference count."
---

<p>clRetainContext – Increment the context reference count.</p> <h2></h2>
<p><b>cl_int clRetainContext(cl_context </b><i>context</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> </i><i></i><i> context </i></p>
<p>The context to retain.</p> <h2>NOTES</h2>
<p><b>clCreateContext</b>(3clc) and <b>clCreateContextFromType</b>(3clc) perform an implicit retain. This is very helpful for 3rd party libraries, which typically get a context passed to them by the application. However, it is possible that the application may delete the context without informing the library. Allowing functions to attach to (i.e. retain) and release a context solves the problem of a context being used by a library no longer being valid.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following values:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid OpenCL context.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateContext</b>(3clc), <b>clCreateContextFromType</b>(3clc), <b>clGetContextInfo</b>(3clc), <b>clReleaseContext</b>(3clc), <b>clGetContextInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 57, section 4.4 - Contexts</p>
