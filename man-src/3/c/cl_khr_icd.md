---
title: "cl_khr_icd(3)"
name: "cl_khr_icd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_icd/"
description: "cl_khr_icd – Provide interoperability between OpenCL and Direct3D 10."
---

<p>cl_khr_icd – Provide interoperability between OpenCL and Direct3D 10.</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION cl_khr_icd : enable</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>This is a platform extension which defines a simple mechanism through which the Khronos OpenCL installable client driver loader (ICD Loader) may expose multiple separate vendor installable client drivers (Vendor ICDs) for OpenCL. An application written against the ICD Loader will be able to access all <b>cl_platform_ids</b> exposed by all vendor implementations with the ICD Loader acting as a demultiplexor. If this extension is supported by an implementation, the string <b>cl_khr_icd</b> will be present in the <b>CL_PLATFORM_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>If the <b>cl_khr_icd</b> extension is supported, then the <b>clIcdGetPlatformIDsKHR</b>(3clc) function is enabled.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>clIcdGetPlatformIDsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 113, section 9.12 - OpenCL Installable Client Driver (ICD)</p>
