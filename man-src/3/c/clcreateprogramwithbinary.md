---
title: "clCreateProgramWithBinary(3)"
name: "clcreateprogramwithbinary"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreateprogramwithbinary/"
description: "clCreateProgramWithBinary – Creates a program object for a context, and loads the binary bits specified by binary into the program object."
---

<p>clCreateProgramWithBinary – Creates a program object for a context, and loads the binary bits specified by binary into the program object.</p> <h2></h2>
<p><b>cl_program clCreateProgramWithBinary(cl_context </b><i>context</i><b>, cl_uint </b><i>num_devices</i><b>, const cl_device_id *</b><i>device_list</i><b>, const size_t *</b><i>lengths</i><b>, const unsigned char *</b><i>*binaries</i><b>, cl_int *</b><i>binary_status</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>Must be a valid OpenCL context.</p>
<p><i> device_list </i></p>
<p>A pointer to a list of devices that are in <i>context</i>. <i>device_list</i> must be a non-NULL value. The binaries are loaded for devices specified in this list.</p>
<p><i> num_devices </i></p>
<p>The number of devices listed in <i>device_list</i>.</p><p>The devices associated with the program object will be the list of devices specified by <i>device_list</i>. The list of devices specified by <i>device_list</i> must be devices associated with <i>context</i>.</p> <p><i> lengths </i></p>
<p>An array of the size in bytes of the program binaries to be loaded for devices specified by <i>device_list</i>.</p>
<p><i> binaries </i></p>
<p>An array of pointers to program binaries to be loaded for devices specified by <i>device_list</i>. For each device given by <i>device_list</i>[i], the pointer to the program binary for that device is given by <i>binaries</i>[i] and the length of this corresponding binary is given by <i>lengths</i>[i]. <i>lengths</i>[i] cannot be zero and <i>binaries</i>[i] cannot be a NULL pointer.</p><p>The program binaries specified by <i>binaries</i> contain the bits that describe one of the following:</p>

<p>• a program executable to be run on the device(s) associated with <i>context</i>.</p>

<p>• a compiled program for device(s) associated with <i>context</i>.</p>

<p>• a library of compiled programs for device(s) associated with <i>context</i>.</p>
<p>The program binary can consist of either or both of device-specific code and/or implementation-specific intermediate representation (IR) which will be converted to the device-specific code.</p> <p><i> binary_status </i></p>
<p>Returns whether the program binary for each device specified in <i>device_list</i> was loaded successfully or not. It is an array of <i>num_devices</i> entries and returns <b>CL_SUCCESS</b> in <i>binary_status</i>[i] if binary was successfully loaded for device specified by <i>device_list</i>[i]; otherwise returns <b>CL_INVALID_VALUE</b> if <i>lengths</i>[i] is zero or if <i>binaries</i>[i] is a NULL value or <b>CL_INVALID_BINARY</b> in <i>binary_status</i>[i] if program binary is not a valid binary for the specified device. If <i>binary_status</i> is NULL, it is ignored.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>OpenCL allows applications to create a program object using the program source or binary and build appropriate program executables. This can be very useful as it allows applications to load program source and then compile and link to generate a program executable online on its first instance for appropriate OpenCL devices in the system. These executables can now be queried and cached by the application. Future instances of the application launching will no longer need to compile and link the program executables. The cached executables can be read and loaded by the application, which can help significantly reduce the application initialization time.</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero program object and <i>errcode_ret</i> is set to CL_SUCCESS if the program object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>device_list</i> is NULL or <i>num_devices</i> is zero;</p>

<p>•CL_INVALID_DEVICE if OpenCL devices listed in <i>device_list</i> are not in the list of devices associated with <i>context</i>.</p>

<p>•CL_INVALID_VALUE if or if <i>lengths</i> or <i>binaries</i> are NULL or if any entry in <i>lengths</i>[i] or <i>binaries</i>[i] is NULL.</p>

<p>•CL_INVALID_BINARY if an invalid program binary was encountered for any device. <i>binary_status</i> will return specific status for each device.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateProgramWithSource</b>(3clc), <b>clReleaseProgram</b>(3clc), <b>clRetainProgram</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 133, section 5.6.1 - Creating Program Objects</p>
