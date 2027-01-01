---
title: "clCreateKernel(3)"
name: "clcreatekernel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatekernel/"
description: "clCreateKernel – Creates a kernel object."
---

<p>clCreateKernel – Creates a kernel object.</p> <h2></h2>
<p><b>cl_kernel clCreateKernel(cl_program </b><i>program</i><b>, const char *</b><i>kernel_name</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> program </i></p>
<p>A program object with a successfully built executable.</p>
<p><i> kernel_name </i></p>
<p>A function name in the program declared with the <b>__kernel</b> qualifier</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>A kernel is a function declared in a program. A kernel is identified by the <b>functionQualifiers</b>(3clc) qualifier applied to any function in a program. A kernel object encapsulates the specific <b>__kernel</b> function declared in a program and the argument values to be used when executing this <b>__kernel</b> function.</p> <h2>ERRORS</h2>
<p><b>clCreateKernel</b> returns a valid non-zero kernel object and <i>errcode_ret</i> is set to CL_SUCCESS if the kernel object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_PROGRAM if <i>program</i> is not a valid program object.</p>

<p>•CL_INVALID_PROGRAM_EXECUTABLE if there is no successfully built executable for <i>program</i>.</p>

<p>•CL_INVALID_KERNEL_NAME if <i>kernel_name</i> is not found in <i>program</i>.</p>

<p>•CL_INVALID_KERNEL_DEFINITION if the function definition for <b>__kernel</b> function given by <i>kernel_name</i> such as the number of arguments, the argument types are not the same for all devices for which the <i>program</i> executable has been built.</p>

<p>•CL_INVALID_VALUE if <i>kernel_name</i> is NULL.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernelsInProgram</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clReleaseKernel</b>(3clc), <b>clSetKernelArg</b>(3clc), <b>clGetKernelInfo</b>(3clc), <b>clGetKernelWorkGroupInfo</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 157, section 5.7.1 - Creating Kernel Objects</p>
