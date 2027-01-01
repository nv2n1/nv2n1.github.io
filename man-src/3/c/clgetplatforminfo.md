---
title: "clGetPlatformInfo(3)"
name: "clgetplatforminfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetplatforminfo/"
description: "clGetPlatformInfo – Get specific information about the OpenCL platform."
---

<p>clGetPlatformInfo – Get specific information about the OpenCL platform.</p> <h2></h2>
<p><b>cl_int clGetPlatformInfo(cl_platform_id </b><i>platform</i><b>, cl_platform_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>platform</i></p>
<p>The platform ID returned by <b>clGetPlatformIDs</b>(3clc) or can be NULL. If <i>platform</i> is NULL, the behavior is implementation-defined.</p>
<p><i>param_name</i></p>
<p>An enumeration constant that identifies the platform information being queried. It can be one of the values specified in the table below.</p>
<p><i>param_value</i></p>
<p>A pointer to memory location where appropriate values for a given <i>param_value</i> will be returned. Possible <i>param_value</i> values returned are listed in the table below. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i>param_value_size</i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size in bytes must be ≥ size of return type specified in the table below.</p>
<p><i>param_value_size_ret</i></p>
<p>Returns the actual size in bytes of data being queried by <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored</p>

<p>OpenCL Platform Queries</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_platform_info</b></td> <td><b>Return Type</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_PLATFORM_PROFILE</b></td> <td>char[]</td> <td>OpenCL profile string. Returns the profile name supported by the implementation. The profile name returned can be one of the following strings: FULL_PROFILE - if the implementation supports the OpenCL specification (functionality defined as part of the core specification and does not require any extensions to be supported). EMBEDDED_PROFILE - if the implementation supports the OpenCL embedded profile. The embedded profile is defined to be a subset for each version of OpenCL.</td> </tr> <tr> <td><b>CL_PLATFORM_VERSION</b></td> <td>char[]</td> <td>OpenCL version string. Returns the OpenCL version supported by the implementation. This version string has the following format: <i>OpenCL&lt;space&gt;&lt;major_version.minor_version&gt;&lt;space&gt;&lt;platform-specific information&gt;</i> The <i>major_version.minor_version</i> value returned will be 1.2.</td> </tr> <tr> <td><b>CL_PLATFORM_NAME</b></td> <td>char[]</td> <td>Platform name string.</td> </tr> <tr> <td><b>CL_PLATFORM_VENDOR</b></td> <td>char[]</td> <td>Platform vendor string.</td> </tr> <tr> <td><b>CL_PLATFORM_EXTENSIONS</b></td> <td>char[]</td> <td>Returns a space-separated list of extension names (the extension names themselves do not contain any spaces) supported by the platform. Extensions defined here must be supported by all devices associated with this platform.</td> </tr>
</table>
 <h2>NOTES</h2>
<p>A null terminated string is returned by OpenCL query function calls if the return type of the information being queried is a char[].</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns the following:</p>

<p>•CL_INVALID_PLATFORM if <i>platform</i> is not a valid platform.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not one of the supported values or if size in bytes specified by <i>param_value_size</i> is less than size of return type and <i>param_value</i> is not a NULL value.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetPlatformIDs</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 33, section 4.1 - Querying Platform Info</p>
