---
title: "clCreateProgramWithBuiltInKernels(3)"
name: "clcreateprogramwithbuiltinkernels"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreateprogramwithbuiltinkernels/"
description: "clCreateProgramWithBuiltInKernels – Creates a program object for a context, and loads the information related to the built-in kernels into a program object."
---

<p>clCreateProgramWithBuiltInKernels – Creates a program object for a context, and loads the information related to the built-in kernels into a program object.</p> <h2></h2>
<p><b>cl_program clCreateProgramWithBuiltInKernels(cl_context </b><i>context</i><b>, cl_uint </b><i>num_devices</i><b>, const cl_device_id *</b><i>device_list</i><b>, const char *</b><i>kernel_names</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>Must be a valid OpenCL context.</p>
<p><i> num_devices </i></p>
<p>The number of devices listed in <i>device_list</i>.</p>
<p><i> device_list </i></p>
<p>A pointer to a list of devices that are in <i>context</i>. <i>device_list</i> must be a non-NULL value. The built-in kernels are loaded for devices specified in this list.</p><p>The devices associated with the program object will be the list of devices specified by <i>device_list</i>. The list of devices specified by <i>device_list</i> must be devices associated with context.</p> <p><i> kernel_names </i></p>
<p>A semi-colon separated list of built-in kernel names.</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero program object and <i>errcode_ret</i> is set to CL_SUCCESS if the program object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>device_list</i> is NULL or <i>num_devices</i> is zero;</p>

<p>•CL_INVALID_VALUE if <i>kernel_names</i> is NULL or <i>kernel_names</i> contains a kernel name that is not supported by any of the devices in <i>device_list</i>.</p>

<p>•CL_INVALID_DEVICE if devices listed in <i>device_list</i> are not in the list of devices associated with <i>context</i>.</p>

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
<p>page 135, section 5.6.1 - Creating Program Objects</p>
