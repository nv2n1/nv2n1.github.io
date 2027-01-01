---
title: "clGetProgramBuildInfo(3)"
name: "clgetprogrambuildinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetprogrambuildinfo/"
description: "clGetProgramBuildInfo – Returns build information for each device in the program object."
---

<p>clGetProgramBuildInfo – Returns build information for each device in the program object.</p> <h2></h2>
<p><b>cl_int clGetProgramBuildInfo(cl_program </b><i>program</i><b>, cl_device_id </b><i>device</i><b>, cl_program_build_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>program</i></p>
<p>Specifies the program object being queried.</p>
<p><i>device</i></p>
<p>Specifies the device for which build information is being queried. <i>device</i> must be a valid device associated with <i>program</i>.</p>
<p><i> param_name </i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetProgramBuildInfo</b> is described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_program_buid_info</b></td> <td><b>Return Type and Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_PROGRAM_BUILD_STATUS</b></td> <td>Return type: cl_build_status Returns the build, compile or link status, whichever was performed last on program for <i>device</i>. This can be one of the following: <b>CL_BUILD_NONE</b>. The build status returned if no <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc) or <b>clLinkProgram</b>(3clc) has been performed on the specified program object for <i>device</i>. <b>CL_BUILD_ERROR</b>. The build status returned if <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc) or <b>clLinkProgram</b>(3clc) whichever was performed last on the specified program object for device generated an error. <b>CL_BUILD_SUCCESS</b>. The build status returned if <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc) or <b>clLinkProgram</b>(3clc) whichever was performed last on the specified program object for <i>device</i> was successful. <b>CL_BUILD_IN_PROGRESS</b>. The build status returned if <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc) or <b>clLinkProgram</b>(3clc) whichever was performed last on the specified program object for <i>device</i> has not finished.</td> </tr> <tr> <td><b>CL_PROGRAM_BUILD_OPTIONS</b></td> <td>Return type: char[] Return the build, compile or link options specified by the options argument in <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc) or <b>clLinkProgram</b>(3clc), whichever was performed last on program for <i>device</i>. If build status of <i>program</i> for <i>device</i> is CL_BUILD_NONE, an empty string is returned.</td> </tr> <tr> <td><b>CL_PROGRAM_BUILD_LOG</b></td> <td>Return type: char[] Return the build, compile or link log for <b>clBuildProgram</b>(3clc), <b>clCompileProgram</b>(3clc) or <b>clLinkProgram</b>(3clc) whichever was performed last on program for <i>device</i>. If build status of program for device is <b>CL_BUILD_NONE</b>, an empty string is returned.</td> </tr> <tr> <td><b>CL_PROGRAM_BINARY_TYPE</b></td> <td>Return type: cl_program_binary_type Return the program binary type for <i>device</i>. This can be one of the following values: <b>CL_PROGRAM_BINARY_TYPE_NONE</b>. There is no binary associated with <i>device</i>. <b>CL_PROGRAM_BINARY_TYPE_COMPILED_OBJECT</b>. A compiled binary is associated with <i>device</i>. This is the case if program was created using <b>clCreateProgramWithSource</b>(3clc) and compiled using <b>clCompileProgram</b>(3clc) or a compiled binary is loaded using <b>clCreateProgramWithBinary</b>(3clc). <b>CL_PROGRAM_BINARY_TYPE_LIBRARY</b>. A library binary is associated with <i>device</i>. This is the case if program was created by <b>clLinkProgram</b>(3clc) which is called with the –createlibrary link option or if a library binary is loaded using <b>clCreateProgramWithBinary</b>(3clc). <b>CL_PROGRAM_BINARY_TYPE_EXECUTABLE</b>. An executable binary is associated with <i>device</i>. This is the case if program was created by <b>clLinkProgram</b>(3clc) without the –createlibrary link option or program was created by <b>clBuildProgram</b>(3clc) or an executable binary is loaded using <b>clCreateProgramWithBinary</b>(3clc).</td> </tr>
</table>
 <p><i>param_value</i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value_size</i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table above.</p>
<p><i>param_value_size_ret</i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>NOTES</h2>
<p>A program binary (compiled binary, library binary or executable binary) built for a parent device can be used by all its sub-devices. If a program binary has not been built for a sub-device, the program binary associated with the parent device will be used.</p>
<p>A program binary for a device specified with <b>clCreateProgramWithBinary</b>(3clc) or queried using <b>clGetProgramInfo</b>(3clc) can be used as the binary for the associated root device, and all sub-devices created from the root-level device or sub-devices thereof.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise it returns the following:</p>

<p>• Returns CL_INVALID_DEVICE if <i>device</i> is not in the list of devices associated with <i>program</i>.</p>

<p>• Returns CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL.</p>

<p>• Returns CL_INVALID_PROGRAM if <i>program</i> is a not a valid program object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetProgramInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 153, section 5.6.7 - Program Object Queries</p>
