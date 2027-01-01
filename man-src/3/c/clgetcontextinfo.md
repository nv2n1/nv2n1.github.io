---
title: "clGetContextInfo(3)"
name: "clgetcontextinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetcontextinfo/"
description: "clGetContextInfo – Query information about a context."
---

<p>clGetContextInfo – Query information about a context.</p> <h2></h2>
<p><b>cl_int clGetContextInfo(cl_context </b><i>context</i><b>, cl_context_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>context </i></p>
<p>Specifies the OpenCL context being queried.</p>
<p><i> param_name </i></p>
<p>An enumeration constant that specifies the information to query. The valid values for <i>param_name</i> are:</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_context_info</b></td> <td><b>Return Type</b></td> <td><b>Information returned in param_value</b></td> </tr> <tr> <td><b>CL_CONTEXT_REFERENCE_COUNT</b></td> <td>cl_uint</td> <td>Return the <i>context</i> reference count. The reference count returned should be considered immediately stale. It is unsuitable for general use in applications. This feature is provided for identifying memory leaks.</td> </tr> <tr> <td><b>CL_CONTEXT_NUM_DEVICES</b></td> <td>cl_uint</td> <td>Return the number of devices in <i>context</i>.</td> </tr> <tr> <td><b>CL_CONTEXT_DEVICES</b></td> <td>cl_device_id[]</td> <td>Return the list of devices in <i>context</i>.</td> </tr> <tr> <td><b>CL_CONTEXT_PROPERTIES</b></td> <td>cl_context_- properties[]</td> <td>Return the <i>properties</i> argument specified in <b>clCreateContext</b>(3clc) or <b>clCreateContextFromType</b>(3clc). If the <i>properties</i> argument specified in <b>clCreateContext</b>(3clc) or <b>clCreateContextFromType</b>(3clc) used to create <i>context</i> is not NULL, the implementation must return the values specified in the <i>properties</i> argument. <i>properties</i> argument specified in <b>clCreateContext</b>(3clc) or <b>clCreateContextFromType</b>(3clc) used to create <i>context</i> is NULL, the implementation may return either a <i>param_value_size_ret</i> of 0, i.e. there is no context property value to be returned or can return a context property value of 0 (where 0 is used to terminate the context properties list) in the memory that <i>param_value</i> points to.</td> </tr> <tr> <td><b>CL_CONTEXT_D3D10_PREFER_- SHARED_RESOURCES_KHR</b></td> <td>cl_bool</td> <td>If the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled, returns CL_TRUE if Direct3D 10 resources created as shared by setting <i>MiscFlags</i> to include <b>D3D10_RESOURCE_MISC_SHARED</b> will perform faster when shared with OpenCL, compared with resources which have not set this flag. Otherwise returns <b>CL_FALSE</b>.</td> </tr> <tr> <td><b>CL_CONTEXT_D3D11_PREFER_- SHARED_RESOURCES_KHR</b></td> <td>cl_bool</td> <td>If the cl_khr_d3d11_sharing extension is supported, Returns <b>CL_TRUE</b> if Direct3D 11 resources created as shared by setting <i>MiscFlags</i> to include <b>D3D11_RESOURCE_MISC_SHARED</b> will perform faster when shared with OpenCL, compared with resources which have not set this flag. Otherwise returns <b>CL_FALSE</b>.</td> </tr>
</table>
 <p><i> </i><i></i><i> param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> </i><i></i><i> param_value_size </i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be greater than or equal to the size of return type as described in the table above.</p>
<p><i> </i><i></i><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data being queried by <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function executed successfully, or one of the errors below:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not one of the supported values or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as specified in the table above and <i>param_value</i> is not a NULL value.</p>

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
<p>page 58, section 4.4 - Contexts</p>
