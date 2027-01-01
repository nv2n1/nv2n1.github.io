---
title: "clCreateKernelsInProgram(3)"
name: "clcreatekernelsinprogram"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatekernelsinprogram/"
description: "clCreateKernelsInProgram – Creates kernel objects for all kernel functions in a program object."
---

<p>clCreateKernelsInProgram – Creates kernel objects for all kernel functions in a program object.</p> <h2></h2>
<p><b>cl_int clCreateKernelsInProgram(cl_program </b><i>program</i><b>, cl_uint </b><i>num_kernels</i><b>, cl_kernel *</b><i>kernels</i><b>, cl_uint *</b><i>num_kernels_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> program </i></p>
<p>A program object with a successfully built executable.</p>
<p><i> num_kernels </i></p>
<p>The size of memory pointed to by <i>kernels</i> specified as the number of <b>cl_kernel</b> entries.</p>
<p><i> kernels </i></p>
<p>The buffer where the kernel objects for kernels in <i>program</i> will be returned. If <i>kernels</i> is NULL, it is ignored. If <i>kernels</i> is not NULL, <i>num_kernels</i> must be greater than or equal to the number of kernels in <i>program</i>.</p>
<p><i> num_kernels_ret </i></p>
<p>The number of kernels in <i>program</i>. If <i>num_kernels_ret</i> is NULL, it is ignored.</p> <h2>NOTES</h2>
<p>Creates kernel objects for all kernel functions in <i>program</i>. Kernel objects are not created for any <b>functionQualifiers</b>(3clc) functions in <i>program</i> that do not have the same function definition across all devices for which a program executable has been successfully built.</p>
<p>Kernel objects can only be created once you have a program object with a valid program source or binary loaded into the program object and the program executable has been successfully built for one or more devices associated with program. No changes to the program executable are allowed while there are kernel objects associated with a program object. This means that calls to <b>clBuildProgram</b>(3clc) and <b>clCompileProgram</b>(3clc) return <b>CL_INVALID_OPERATION</b> if there are kernel objects attached to a program object. The OpenCL context associated with <i>program</i> will be the context associated with <i>kernel</i>. The list of devices associated with <i>program</i> are the devices associated with kernel. Devices associated with a program object for which a valid program executable has been built can be used to execute kernels declared in the program object.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the kernel objects are successfully allocated. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_PROGRAM if <i>program</i> is not a valid program object.</p>

<p>•CL_INVALID_PROGRAM_EXECUTABLE if there is no successfully built executable for any device in <i>program</i>.</p>

<p>•CL_INVALID_VALUE if <i>kernels</i> is not NULL and <i>num_kernels</i> is less than the number of kernels in <i>program</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernel</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clReleaseKernel</b>(3clc), <b>clSetKernelArg</b>(3clc), <b>clGetKernelInfo</b>(3clc), <b>clGetKernelWorkGroupInfo</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 158, section 5.7.1 - Creating Kernel Objects</p>
