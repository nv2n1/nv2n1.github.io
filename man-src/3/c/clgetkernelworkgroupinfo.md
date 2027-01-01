---
title: "clGetKernelWorkGroupInfo(3)"
name: "clgetkernelworkgroupinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetkernelworkgroupinfo/"
description: "clGetKernelWorkGroupInfo – Returns information about the kernel object that may be specific to a device."
---

<p>clGetKernelWorkGroupInfo – Returns information about the kernel object that may be specific to a device.</p> <h2></h2>
<p><b>cl_int clGetKernelWorkGroupInfo(cl_kernel </b><i>kernel</i><b>, cl_device_id </b><i>device</i><b>, cl_kernel_work_group_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> kernel </i></p>
<p>Specifies the kernel object being queried.</p>
<p><i> device </i></p>
<p>Identifies a specific device in the list of devices associated with <i>kernel</i>. The list of devices is the list of devices in the OpenCL context that is associated with <i>kernel</i>. If the list of devices associated with <i>kernel</i> is a single device, <i>device</i> can be a NULL value.</p>
<p><i> param_name </i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetKernelWorkGroupInfo</b> is described in the table below.</p>
<p><i> param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> param_value_size </i></p>
<p>Used to specify the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_kernel_work_group_info</b></td> <td><b>Return Type</b></td> <td><b>Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_KERNEL_GLOBAL_WORK_SIZE</b></td> <td>size_t[3]</td> <td>This provides a mechanism for the application to query the maximum global size that can be used to execute a kernel (i.e. <i>global_work_size</i> argument to <b>clEnqueueNDRangeKernel</b>(3clc)) on a custom device given by <i>device</i> or a built-in kernel on an OpenCL device given by <i>device</i>. If <i>device</i> is not a custom device or <i>kernel</i> is not a built-in kernel, <b>clGetKernelArgInfo</b>(3clc) returns the error <b>CL_INVALID_VALUE</b>.</td> </tr> <tr> <td><b>CL_KERNEL_WORK_GROUP_SIZE</b></td> <td>size_t</td> <td>This provides a mechanism for the application to query the maximum work-group size that can be used to execute a kernel on a specific device given by <i>device</i>. The OpenCL implementation uses the resource requirements of the kernel (register usage etc.) to determine what this work-group size should be.</td> </tr> <tr> <td><b>CL_KERNEL_COMPILE_- WORK_GROUP_SIZE</b></td> <td>size_t[3]</td> <td>Returns the work-group size specified by the <b>__attribute__((reqd_work_group_size(X, Y, Z)))</b> qualifier. See <b>functionQualifiers</b>(3clc). If the work-group size is not specified using the above attribute qualifier (0, 0, 0) is returned.</td> </tr> <tr> <td><b>CL_KERNEL_LOCAL_MEM_SIZE</b></td> <td>cl_ulong</td> <td>Returns the amount of local memory in bytes being used by a kernel. This includes local memory that may be needed by an implementation to execute the kernel, variables declared inside the kernel with the <b>local</b>(3clc) address qualifier and local memory to be allocated for arguments to the kernel declared as pointers with the <b>local</b>(3clc) address qualifier and whose size is specified with <b>clSetKernelArg</b>(3clc). If the local memory size, for any pointer argument to the kernel declared with the <b>local</b>(3clc) address qualifier, is not specified, its size is assumed to be 0.</td> </tr> <tr> <td><b>CL_KERNEL_PREFERRED_WORK_- GROUP_SIZE_MULTIPLE</b></td> <td>size_t</td> <td>Returns the preferred multiple of workgroup size for launch. This is a performance hint. Specifying a workgroup size that is not a multiple of the value returned by this query as the value of the local work size argument to <b>clEnqueueNDRangeKernel</b>(3clc)will not fail to enqueue the kernel for execution unless the work-group size specified is larger than the device maximum.</td> </tr> <tr> <td><b>CL_KERNEL_PRIVATE_MEM_SIZE</b></td> <td>cl_ulong</td> <td>Returns the minimum amount of private memory, in bytes, used by each workitem in the kernel. This value may include any private memory needed by an implementation to execute the kernel, including that used by the language built-ins and variable declared inside the kernel with the <b>private</b>(3clc) qualifier.</td> </tr>
</table>
 <p><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_DEVICE if <i>device</i> is not in the list of devices associated with <i>kernel</i> or if <i>device</i> is NULL but there is more than one device associated with <i>kernel</i>.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is <b>CL_KERNEL_GLOBAL_WORK_SIZE</b> and <i>device</i> is not a custom device or <i>kernel</i> is not a built-in kernel.</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is a not a valid kernel object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateKernel</b>(3clc), <b>clCreateKernelsInProgram</b>(3clc), <b>clReleaseKernel</b>(3clc), <b>clRetainKernel</b>(3clc), <b>clSetKernelArg</b>(3clc), <b>clGetKernelInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 164, section 5.7.3 - Kernel Object Queries</p>
