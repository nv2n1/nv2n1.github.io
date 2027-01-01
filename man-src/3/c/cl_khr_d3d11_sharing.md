---
title: "cl_khr_d3d11_sharing(3)"
name: "cl_khr_d3d11_sharing"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_d3d11_sharing/"
description: "cl_khr_d3d11_sharing – Provide interoperability between OpenCL and Direct3D 11."
---

<p>cl_khr_d3d11_sharing – Provide interoperability between OpenCL and Direct3D 11.</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION cl_khr_d3d11_sharing : enable</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The goal of this extension is to provide interoperability between OpenCL and Direct3D 11. This is designed to function analogously to the <b>cl_khr_gl_sharing</b>(3clc) as defined in sections 9.7 and 9.8. If this extension is supported by an implementation, the string &quot;cl_khr_d3d11_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc).</p>
<p>The interfaces for this extension are provided in the header file cl_d3d11.h.</p>
<p>If the <b>cl_khr_d3d11_sharing</b> extension is supported, then the following functions are enabled:</p>

<p>•<b>clGetDeviceIDsFromD3D11KHR</b>(3clc).RE</p>
<p>•<b>clCreateFromD3D11BufferKHR</b>(3clc).RE</p>
<p>•<b>clCreateFromD3D11Texture2DKHR</b>(3clc).RE</p>
<p>•<b>clCreateFromD3D11Texture3DKHR</b>(3clc).RE</p>
<p>•<b>clEnqueueAcquireD3D11ObjectsKHR</b>(3clc).RE</p>
<p>•<b>clEnqueueReleaseD3D11ObjectsKHR</b>(3clc).RE</p><p>The OpenCL functions enabled by the <b>cl_khr_d3d11_sharing</b> extension allow applications to use Direct3D 11 resources as OpenCL memory objects. This allows efficient sharing of data between OpenCL and Direct3D 11. The OpenCL API may be used to execute kernels that read and/or write memory objects that are also Direct3D 11 resources. An OpenCL image object may be created from a Direct3D 11 texture resource. An OpenCL buffer object may be created from a Direct3D 11 buffer resource. OpenCL memory objects may be created from Direct3D 11 objects if and only if the OpenCL context has been created from a Direct3D 11 device.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>clGetDeviceIDsFromD3D11KHR</b>(3clc), <b>clCreateFromD3D11BufferKHR</b>(3clc), <b>clCreateFromD3D11Texture2DKHR</b>(3clc), <b>clCreateFromD3D11Texture3DKHR</b>(3clc), <b>clEnqueueAcquireD3D10ObjectsKHR</b>(3clc), <b>clEnqueueReleaseD3D11ObjectsKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 97, section 9.11 - Sharing Memory Objects with Direct3D 11</p>
