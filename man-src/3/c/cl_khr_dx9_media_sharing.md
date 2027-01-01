---
title: "cl_khr_dx9_media_sharing(3)"
name: "cl_khr_dx9_media_sharing"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_dx9_media_sharing/"
description: "cl_khr_dx9_media_sharing – Provide interoperability between OpenCL and selecgted adapter APIs (only DX9 at this time)."
---

<p>cl_khr_dx9_media_sharing – Provide interoperability between OpenCL and selecgted adapter APIs (only DX9 at this time).</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION cl_khr_dx9_media_sharing : enable</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The interfaces for this extension are provided in the header file cl_dx9_media_sharing.h.</p>
<p>If the <b>cl_khr_dx9_media_sharing</b> extension is supported, then the following functions are enabled:</p>

<p>•<b>clGetDeviceIDsFromDX9MediaAdapterKHR</b>(3clc).RE</p>
<p>•<b>clCreateFromDX9MediaSurfaceKHR</b>(3clc).RE</p>
<p>•<b>clEnqueueAcquireDX9MediaSurfacesKHR</b>(3clc).RE</p>
<p>•<b>clEnqueueReleaseDX9MediaSurfacesKHR</b>(3clc).RE</p><p>The OpenCL functions enabled by the <b>cl_khr_dx9_media_sharing</b> extension allow applications to use media surfaces as OpenCL memory objects. This allows efficient sharing of data between OpenCL and selected adapter APIs (only DX9 for now). If this extension is supported, an OpenCL image object can be created from a media surface and the OpenCL API can be used to execute kernels that read and/or write memory objects that are media surfaces. Note that OpenCL memory objects may be created from the adapter media surface if and only if the OpenCL context has been created from that adapter.</p>
<p>If this extension is supported by an implementation, the string &quot;cl_khr_dx9_media_sharing&quot; will be present in the <b>CL_PLATFORM_EXTENSIONS</b> or <b>CL_DEVICE_EXTENSIONS</b> string described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc)</p>
<p>As currently proposed the interfaces for this extension would be provided in cl_dx9_media_sharing.h.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>clGetDeviceIDsFromDX9MediaAdapterKHR</b>(3clc), <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc), <b>clEnqueueAcquireDX9MediaSurfacesKHR</b>(3clc), <b>clEnqueueReleaseDX9MediaSurfacesKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 83, section 9.10 - DX9 Media Surface Sharing</p>
