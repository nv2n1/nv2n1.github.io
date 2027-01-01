---
title: "clGetKernelInfo(3)"
name: "clgetkernelinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetkernelinfo/"
description: "clGetKernelInfo – Returns information about the kernel object."
---

<p>clGetKernelInfo – Returns information about the kernel object.</p> <h2></h2>
<p><b>cl_int clGetKernelInfo(cl_kernel </b><i>kernel</i><b>, cl_kernel_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> kernel </i></p>
<p>Specifies the kernel object being queried.</p>
<p><i> param_name </i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetKernelInfo</b> is described in the table below.</p>
<p><i> param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> param_value_size </i></p>
<p>Used to specify the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_kernel_info</b></td> <td><b>Return Type</b></td> <td><b>Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_KERNEL_FUNCTION_NAME</b></td> <td>char[]</td> <td>Return the kernel function name.</td> </tr> <tr> <td><b>CL_KERNEL_NUM_ARGS</b></td> <td>cl_uint</td> <td>Return the number of arguments to <i>kernel</i>.</td> </tr> <tr> <td><b>CL_KERNEL_REFERENCE_COUNT</b></td> <td>cl_uint</td> <td>Return the <i>kernel</i> reference count.</td> </tr> <tr> <td><b>CL_KERNEL_CONTEXT</b></td> <td>cl_context</td> <td>Return the context associated with <i>kernel</i>.</td> </tr> <tr> <td><b>CL_KERNEL_PROGRAM</b></td> <td>cl_program</td> <td>Return the program object associated with <i>kernel</i>.</td> </tr> <tr> <td><b>CL_KERNEL_ATTRIBUTES</b></td> <td>char[]</td> <td>Returns any attributes specified using the __<b>attribute</b>(3clc)__ qualifier with the kernel function declaration in the program source. These attributes include those on the __<b>attribute</b>(3clc)__ page and other attributes supported by an implementation. Attributes are returned as they were declared inside __<b>attribute</b>(3clc)__((...)), with any surrounding whitespace and embedded newlines removed. When multiple attributes are present, they are returned as a single, space delimited string.</td> </tr>
</table>
 <p><i> param_value_size_ret </i></p>
<p>the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL.</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is not a valid kernel object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernel</b>(3clc), <b>clCreateKernelsInProgram</b>(3clc), <b>clGetKernelArgInfo</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clReleaseKernel</b>(3clc), <b>clSetKernelArg</b>(3clc), <b>clGetKernelWorkGroupInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 162, section 5.7.3 - Kernel Object Queries (updated for 1.2 rev 14)</p>
