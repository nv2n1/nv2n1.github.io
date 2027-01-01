---
title: "clIcdGetPlatformIDsKHR(3)"
name: "clicdgetplatformidskhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clicdgetplatformidskhr/"
description: "clIcdGetPlatformIDsKHR – Obtain the list of platforms accessible through the Khronos ICD Loader."
---

<p>clIcdGetPlatformIDsKHR – Obtain the list of platforms accessible through the Khronos ICD Loader.</p> <h2></h2>
<p><b>cl_int clIcdGetPlatformIDsKHR(cl_uint </b><i>num_entries</i><b>, cl_platform_id *</b><i>platforms</i><b>, cl_uint *</b><i>num_platforms</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>num_entries</i></p>
<p>The number of <b>cl_platform_id</b> entries that can be added to <i>platforms</i>. If <i>platforms</i> is not NULL, then <i>num_entries</i> must be greater than zero.</p>
<p><i>platforms</i></p>
<p>Returns a list of OpenCL platforms available for access through the Khronos ICD Loader. The <b>cl_platform_id</b> values returned in <i>platforms</i> are ICD compatible and can be used to identify a specific OpenCL platform. If the <i>platforms</i> argument is NULL, then this argument is ignored. The number of OpenCL platforms returned is the minimum of the value specified by <i>num_entries</i> or the number of OpenCL platforms available.</p>
<p><i>num_platforms</i></p>
<p>Returns the number of OpenCL platforms available. If <i>num_platforms</i> is NULL, then this argument is ignored.</p> <h2>NOTES</h2>
<p>This function is enabled by the <b>cl_khr_icd</b>(3clc) extension.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns the following:</p>

<p>•CL_PLATFORM_NOT_FOUND_KHR if zero platforms are available.</p>

<p>•CL_INVALID_VALUE if <i>num_entries</i> is equal to zero and <i>platforms</i> is not NULL or if both <i>num_platforms</i> and <i>platforms</i> are NULL.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetPlatformIDs</b>(3clc), <b>cl_khr_icd</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 116, section 9.12.9 - Additions to chapter 4...</p>
