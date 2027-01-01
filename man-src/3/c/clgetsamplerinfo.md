---
title: "clGetSamplerInfo(3)"
name: "clgetsamplerinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetsamplerinfo/"
description: "clGetSamplerInfo – Returns information about the sampler object."
---

<p>clGetSamplerInfo – Returns information about the sampler object.</p> <h2></h2>
<p><b>cl_int clGetSamplerInfo(cl_sampler </b><i>sampler</i><b>, cl_sampler_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>sampler</i></p>
<p>Specifies the sampler being queried.</p>
<p><i>param_name</i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetSamplerInfo</b> is described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_sampler_info</b></td> <td><b>Return Type and Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_SAMPLER_REFERENCE_COUNT</b></td> <td>Return type: cl_uint Return the <i>sampler</i> reference count. The reference count returned should be considered immediately stale. It is unsuitable for general use in applications. This feature is provided for identifying memory leaks.</td> </tr> <tr> <td><b>CL_SAMPLER_CONTEXT</b></td> <td>Return type: cl_context Return the context specified when the sampler is created.</td> </tr> <tr> <td><b>CL_SAMPLER_NORMALIZED_COORDS</b></td> <td>Return type: cl_bool Return the normalized coords value associated with <i>sampler</i>.</td> </tr> <tr> <td><b>CL_SAMPLER_ADDRESSING_MODE</b></td> <td>Return type: cl_addressing_mode Return the addressing mode value associated with <i>sampler</i>.</td> </tr> <tr> <td><b>CL_SAMPLER_FILTER_MODE</b></td> <td>Return type: cl_filter_mode Return the filter mode value associated with <i>sampler</i>.</td> </tr>
</table>
 <p><i>param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> param_value_size </i></p>
<p>Specifies the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table above.</p>
<p><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data copied to <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL</p>

<p>•CL_INVALID_SAMPLER if <i>sampler</i> is a not a valid sampler object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateSampler</b>(3clc), <b>clRetainSampler</b>(3clc), <b>clReleaseSampler</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 130, section 5.5.2 - Sampler Object Queries</p>
