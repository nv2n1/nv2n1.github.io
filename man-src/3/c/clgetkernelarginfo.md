---
title: "clGetKernelArgInfo(3)"
name: "clgetkernelarginfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetkernelarginfo/"
description: "clGetKernelArgInfo – Returns information about the arguments of a kernel."
---

<p>clGetKernelArgInfo – Returns information about the arguments of a kernel.</p> <h2></h2>
<p><b>cl_int clGetKernelArgInfo(cl_kernel </b><i>kernel</i><b>, cl_uint </b><i>arg_indx</i><b>, cl_kernel_arg_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> kernel </i></p>
<p>Specifies the kernel object being queried.</p>
<p><i> arg_indx </i></p>
<p>The argument index. Arguments to the kernel are referred by indices that go from 0 for the leftmost argument to <i>n</i> - 1, where <i>n</i> is the total number of arguments declared by a kernel.</p>
<p><i> param_name </i></p>
<p>Specifies the argument information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetKernelArgInfo</b> is described in the table below.</p>
<p><i> param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> param_value_size </i></p>
<p>Used to specify the size in bytes of memory pointed to by <i>param_value</i>. This size must be &gt; size of return type as described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_kernel_arg_info</b></td> <td><b>Return Type</b></td> <td><b>Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_KERNEL_ARG_ADDRESS_QUALIFIER</b></td> <td>cl_kernel_arg_- address_qualifier</td> <td>Returns the address qualifier specified for the argument given by <i>arg_indx</i>. This can be one of the following values: <b>CL_KERNEL_ARG_ADDRESS_GLOBAL</b> <b>CL_KERNEL_ARG_ADDRESS_LOCAL</b> <b>CL_KERNEL_ARG_ADDRESS_CONSTANT</b> <b>CL_KERNEL_ARG_ADDRESS_PRIVATE</b> If no address qualifier is specified, the default address qualifier which is <b>CL_KERNEL_ARG_ADDRESS_PRIVATE</b> is returned.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>CL_KERNEL_ARG_ACCESS_QUALIFIER</b></td> <td>cl_kernel_arg_- access_qualifier</td> <td>Returns the access qualifier specified for the argument given by <i>arg_indx</i>. This can be one of the following values: <b>CL_KERNEL_ARG_ACCESS_READ_ONLY</b> <b>CL_KERNEL_ARG_ACCESS_WRITE_ONLY</b> <b>CL_KERNEL_ARG_ACCESS_READ_WRITE</b> <b>CL_KERNEL_ARG_ACCESS_NONE</b> If argument is not an image type, <b>CL_KERNEL_ARG_ACCESS_NONE</b> is returned. If argument is an image type, the access qualifier specified or the default access qualifier is returned.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>CL_KERNEL_ARG_TYPE_NAME</b></td> <td>char[]</td> <td>Returns the type name specified for the argument given by <i>arg_indx</i>. The type name returned will be the argument type name as it was declared with any whitespace removed. If argument type name is an unsigned scalar type (i.e. unsigned char, unsigned short, unsigned int, unsigned long), uchar, ushort, uint and ulong will be returned. The argument type name returned does not include any type qualifiers.</td> </tr> <tr> <td><b>CL_KERNEL_ARG_TYPE_QUALIFIER</b></td> <td>cl_kernel_arg- type_qualifier</td> <td>Returns the type qualifier specified for the argument given by <i>arg_indx</i>. The returned value can be: <b>CL_KERNEL_ARG_TYPE_CONST</b>, <b>CL_KERNEL_ARG_TYPE_RESTRICT</b>, <b>CL_KERNEL_ARG_TYPE_VOLATILE</b>, a combination of the above enums or <b>CL_KERNEL_ARG_TYPE_NONE</b>. NOTE: <b>CL_KERNEL_ARG_TYPE_VOLATILE</b> is returned if the argument is a pointer and the pointer is declared with the volatile qualifier.</td> </tr> <tr> <td><b>CL_KERNEL_ARG_NAME</b></td> <td>char[]</td> <td>Returns the name specified for the argument given by <i>arg_indx</i>.</td> </tr>
</table>
 <p><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>NOTES</h2>
<p>Kernel argument information is only available if the program object associated with <i>kernel</i> is created with <b>clCreateProgramWithSource</b>(3clc) and the program executable is built with the -cl-kernel-arg-info option specified in <i>options</i> argument to <b>clBuildProgram</b>(3clc) or <b>clCompileProgram</b>(3clc).</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_ARG_INDEX if <i>arg_indx</i> is not a valid argument index.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL</p>

<p>•CL_KERNEL_ARG_INFO_NOT_AVAILABLE if the argument information is not available for kernel.</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is not a valid kernel object.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernel</b>(3clc), <b>clGetKernelInfo</b>(3clc), <b>clCreateKernelsInProgram</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clReleaseKernel</b>(3clc), <b>clSetKernelArg</b>(3clc), <b>clGetKernelWorkGroupInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 166, section 5.7.3 - Kernel Object Queries (updated for 1.2 rev 14)</p>
