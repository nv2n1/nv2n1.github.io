---
title: "clGetPlatformIDs(3)"
name: "clgetplatformids"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetplatformids/"
description: "clGetPlatformIDs – Obtain the list of platforms available."
---

<p>clGetPlatformIDs – Obtain the list of platforms available.</p> <h2></h2>
<p><b>cl_int clGetPlatformIDs(cl_uint </b><i>num_entries</i><b>, cl_platform_id *</b><i>platforms</i><b>, cl_uint *</b><i>num_platforms</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>num_entries</i></p>
<p>The number of cl_platform_id entries that can be added to <i>platforms</i>. If <i>platforms</i> is not NULL, the <i>num_entries</i> must be greater than zero.</p>
<p><i>platforms</i></p>
<p>Returns a list of OpenCL platforms found. The cl_platform_id values returned in <i>platforms</i> can be used to identify a specific OpenCL platform. If <i>platforms</i> argument is NULL, this argument is ignored. The number of OpenCL platforms returned is the mininum of the value specified by <i>num_entries</i> or the number of OpenCL platforms available.</p>
<p><i>num_platforms</i></p>
<p>Returns the number of OpenCL platforms available. If <i>num_platforms</i> is NULL, this argument is ignored.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise it returns CL_INVALID_VALUE if <i>num_entries</i> is equal to zero and <i>platforms</i> is not NULL, or if both <i>num_platforms</i> and <i>platforms</i> are NULL.</p>
<p>Returns CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetPlatformInfo</b>(3clc), <b>clGetDeviceInfo</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 33, section 4.1 - Querying Platform Info</p>
