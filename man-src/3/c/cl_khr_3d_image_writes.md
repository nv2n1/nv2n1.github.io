---
title: "cl_khr_3d_image_writes(3)"
name: "cl_khr_3d_image_writes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_3d_image_writes/"
description: "cl_khr_3d_image_writes – Extension to enable writes to 3D image memory objects."
---

<p>cl_khr_3d_image_writes – Extension to enable writes to 3D image memory objects.</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION cl_khr_3d_image_writes : enable</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>OpenCL supports 2D image memory objects that can be read or written by kernels. Reads and writes to the same 2D image memory object are not supported in a kernel. OpenCL also supports reads to 3D image memory objects in kernels. Writes to a 3D image memory object are not supported unless the <b>cl_khr_3d_image_writes</b> extension is implemented. Reads and writes to the same 3D image memory object are not allowed in a kernel.</p>
<p>An application that wants to use this extension to write to 3D image memory objects will need to include the #pragma OPENCL EXTENSION cl_khr_3d_image_writes : enable directive in the OpenCL program source.</p>
<p>The <b>write_image3d</b>(3clc) are implemented by the <b>cl_khr_3d_image_writes</b> extension.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>cl_image_format</b>(3clc), <b>imageFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 12, section 9.4 - Writing to 3D image memory objects</p>
