---
title: "clReleaseKernel(3)"
name: "clreleasekernel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clreleasekernel/"
description: "clReleaseKernel – Decrements the kernel reference count."
---

<p>clReleaseKernel – Decrements the kernel reference count.</p> <h2></h2>
<p><b>cl_int clReleaseKernel(cl_kernel </b><i>kernel</i><b>);</b></p> <h2>NOTES</h2>
<p>The kernel object is deleted once the number of instances that are retained to <i>kernel</i> become zero and the kernel object is no longer needed by any enqueued commands that use <i>kernel</i>.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the kernel objects are successfully alloctaed. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is not a valid kernel object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernel</b>(3clc), <b>clCreateKernelsInProgram</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clSetKernelArg</b>(3clc), <b>clGetKernelInfo</b>(3clc), <b>clGetKernelWorkGroupInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 159, section 5.7.1 - Creating Kernel Objects</p>
