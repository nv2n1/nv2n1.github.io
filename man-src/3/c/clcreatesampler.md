---
title: "clCreateSampler(3)"
name: "clcreatesampler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatesampler/"
description: "clCreateSampler – Creates a sampler object."
---

<p>clCreateSampler – Creates a sampler object.</p> <h2></h2>
<p><b>cl_sampler clCreateSampler(cl_context </b><i>context</i><b>, cl_bool </b><i>normalized_coords</i><b>, cl_addressing_mode </b><i>addressing_mode</i><b>, cl_filter_mode </b><i>filter_mode</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>Must be a valid OpenCL context.</p>
<p><i> normalized_coords </i></p>
<p>Determines if the image coordinates specified are normalized (if <i>normalized_coords</i> is <b>CL_TRUE</b>) or not (if <i>normalized_coords</i> is <b>CL_FALSE</b>).</p>
<p><i> addressing_mode </i></p>
<p>Specifies how out-of-range image coordinates are handled when reading from an image. This can be set to <b>CL_ADDRESS_MIRRORED_REPEAT</b>, <b>CL_ADDRESS_REPEAT</b>, <b>CL_ADDRESS_CLAMP_TO_EDGE</b>, <b>CL_ADDRESS_CLAMP</b>, and <b>CL_ADDRESS_NONE</b>.</p>
<p><i> filter_mode </i></p>
<p>Specifies the type of filter that must be applied when reading an image. This can be <b>CL_FILTER_NEAREST</b> or <b>CL_FILTER_LINEAR</b>.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>A sampler object describes how to sample an image when the image is read in the kernel. The built-in functions to read from an image in a kernel take a sampler as an argument. The sampler arguments to the image read function can be sampler objects created using OpenCL functions and passed as argument values to the kernel or can be samplers declared inside a kernel. In this section we discuss how sampler objects are created using OpenCL functions.</p>
<p>For more information about working with samplers, see <b>sampler_t</b>(3clc)</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero sampler object and <i>errcode_ret</i> is set to CL_SUCCESS if the sampler object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>addressing_mode</i>, <i>filter_mode</i>, or <i>normalized_coords</i> or a combination of these argument values are not valid.</p>

<p>•CL_INVALID_OPERATION if images are not supported by any device associated with <i>context</i> (i.e. CL_DEVICE_IMAGE_SUPPORT specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc) is CL_FALSE).</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clRetainSampler</b>(3clc), <b>clReleaseSampler</b>(3clc), <b>clGetSamplerInfo</b>(3clc), <b>classDiagram</b>(3clc) <b>sampler_t</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 128, section 5.5.1 - Creating Sampler Objects</p>
