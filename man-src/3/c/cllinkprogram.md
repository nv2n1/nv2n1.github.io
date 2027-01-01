---
title: "clLinkProgram(3)"
name: "cllinkprogram"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cllinkprogram/"
description: "clLinkProgram – Links a set of compiled program objects and libraries for all the devices or a specific device(s) in the OpenCL context and creates an executable."
---

<p>clLinkProgram – Links a set of compiled program objects and libraries for all the devices or a specific device(s) in the OpenCL context and creates an executable.</p> <h2></h2>
<p><b>cl_program clLinkProgram(cl_context </b><i>context</i><b>, cl_uint </b><i>num_devices</i><b>, const cl_device_id *</b><i>device_list</i><b>, const char *</b><i>options</i><b>, cl_uint </b><i>num_input_programs</i><b>, const cl_program *</b><i>input_programs</i><b>, void </b><i>(CL_CALLBACK *pfn_notify) (cl_program program, void *user_data)</i><b>, void *</b><i>user_data</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>Must be a valid OpenCL context.</p>
<p><i> device_list </i></p>
<p>A pointer to a list of devices that are in <i>context</i>. If <i>device_list</i> is a NULL value, the link is performed for all devices associated with <i>context</i> for which a compiled object is available. If <i>device_list</i> is a non-NULL value, the compile is performed for devices specified in this list for which a source has been loaded.</p>
<p><i> num_devices </i></p>
<p>The number of devices listed in <i>device_list</i>.</p>
<p><i> options </i></p>
<p>A pointer to a null-terminated string of characters that describes the link options to be used for building the program executable. See <b>clBuildProgram</b>(3clc) for a list of supported compiler and linker options.</p>
<p><i> num_input_programs </i></p>
<p>Specifies the number of programs in array referenced by <i>input_programs</i>.</p>
<p><i> input_programs </i></p>
<p>An array of program objects that are compiled binaries or libraries that are to be linked to create the program executable. For each device in <i>device_list</i> or if <i>device_list</i> is NULL the list of devices associated with <i>context</i>, the following cases occur:</p>
<p>•All programs specified by <i>input_programs</i> contain a compiled binary or library for the device. In this case, a link is performed to generate a program executable for this device.</p>

<p>•None of the programs contain a compiled binary or library for that device. In this case, no link is performed and there will be no program executable generated for this device.</p>

<p>•All other cases will return a <b>CL_INVALID_OPERATION</b> error.</p> <p><i> pfn_notify </i></p>
<p>A function pointer to a notification routine. The notification routine is a callback function that an application can register and which will be called when the program executable has been built (successfully or unsuccessfully).</p><p>If <i>pfn_notify</i> is not NULL, <b>clLinkProgram</b> does not need to wait for the linker to complete and can return immediately once the linking operation can begin. Once the linker has completed, the <i>pfn_notify</i> callback function is called which returns the program object returned by <b>clLinkProgram</b>. The application can query the link status and log for this program object. This callback function may be called asynchronously by the OpenCL implementation. It is the application’s responsibility to ensure that the callback function is thread-safe.</p>
<p>If <i>pfn_notify</i> is NULL, <b>clLinkProgram</b> does not return until the linker has completed.</p> <p><i> user_data </i></p>
<p>Will be passed as an argument when <i>pfn_notify</i> is called. <i>user_data</i> can be NULL.</p> <h2>NOTES</h2>
<p><b>clLinkProgram</b> creates a new program object which contains this executable. The executable binary can be queried using <b>clGetProgramInfo</b>(3clc)(program, <b>CL_PROGRAM_BINARIES</b>, ...) and can be specified to <b>clCreateProgramWithBinary</b>(3clc) to create a new program object.</p>
<p>The devices associated with the returned program object will be the list of devices specified by <i>device_list</i> or if <i>device_list</i> is NULL it will be the list of devices associated with <i>context</i>.</p>
<p>The linking operation can begin if the context, list of devices, input programs and linker options specified are all valid and appropriate host and device resources needed to perform the link are available. If the linking operation can begin, <b>clLinkProgram</b> returns a valid non-zero program object.</p> <h2>ERRORS</h2>
<p>If <i>pfn_notify</i> is NULL, the <i>errcode_ret</i> will be set to <b>CL_SUCCESS</b> if the link operation was successful and <b>CL_LINK_FAILURE</b> if there is a failure to link the compiled binaries and/or libraries.</p>
<p>If <i>pfn_notify</i> is not NULL, <b>clLinkProgram</b> does not have to wait until the linker to complete and can return <b>CL_SUCCESS</b> in <i>errcode_ret</i> if the linking operation can begin. The <i>pfn_notify</i> callback function will return a <b>CL_SUCCESS</b> or <b>CL_LINK_FAILURE</b> if the linking operation was successful or not.</p>
<p>Otherwise <b>clLinkProgram</b> returns a NULL program object with an appropriate error in <i>errcode_ret</i>. The application should query the linker status of this program object to check if the link was successful or not. The list of errors that can be returned are:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>device_list</i> is NULL and <i>num_devices</i> is greater than zero, or if <i>device_list</i> is not NULL and <i>num_devices</i> is zero.</p>

<p>•CL_INVALID_VALUE if <i>num_input_programs</i> is zero and <i>input_programs</i> is NULL or if <i>num_input_programs</i> is zero and <i>input_programs</i> is not NULL or if <i>num_input_programs</i> is not zero and <i>input_programs</i> is NULL.</p>

<p>•CL_INVALID_PROGRAM if programs specified in <i>input_programs</i> are not valid program objects.</p>

<p>•CL_INVALID_VALUE if <i>pfn_notify</i> is NULL but user_data is not NULL.</p>

<p>•CL_INVALID_DEVICE if OpenCL devices listed in <i>device_list</i> are not in the list of devices associated with <i>context</i>.</p>

<p>•CL_INVALID_LINKER_OPTIONS if the linker options specified by <i>options</i> are invalid</p>

<p>•CL_INVALID_OPERATION if the compilation or build of a program executable for any of the devices listed in <i>device_list</i> by a previous call to <b>clCompileProgram</b>(3clc) or <b>clBuildProgram</b>(3clc) for program has not completed.</p>

<p>•CL_INVALID_OPERATION if the rules for devices containing compiled binaries or libraries as described in <i>input_programs</i> argument above are not followed.</p>

<p>•CL_LINKER_NOT_AVAILABLE if a linker is not available i.e. <b>CL_DEVICE_LINKER_AVAILABLE</b> specified in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc) is set to <b>CL_FALSE</b>.</p>

<p>•CL_LINK_PROGRAM_FAILURE if there is a failure to link the compiled binaries and/or libraries.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetDeviceInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 142, section 5.6.3 - Separate Compilation and Linking of Programs</p>
