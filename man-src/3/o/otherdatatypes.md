---
title: "otherDataTypes(3)"
name: "otherdatatypes"
section: "3"
letter: "o"
url: "/docs/linux/man/3-otherdatatypes/"
description: "Other_Data_Types – Other Built-in Data Types"
---

<p>Other_Data_Types – Other Built-in Data Types</p> <h2>DESCRIPTION</h2>
<p>The following table describes other data types supported by OpenCL:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>image2d_t</b></td> <td>A 2D image. See individual <b>imageFunctions</b>(3clc) for more information.</td> </tr> <tr> <td><b>image3d_t</b></td> <td>A 3D image. See individual <b>imageFunctions</b>(3clc) for more information.</td> </tr> <tr> <td><b>image2d_array_t</b></td> <td>A 2D image array. See individual <b>imageFunctions</b>(3clc) for more information.</td> </tr> <tr> <td><b>image1d_t</b></td> <td>A 1D image. See individual <b>imageFunctions</b>(3clc) for more information.</td> </tr> <tr> <td><b>image1d_buffer_t</b></td> <td>A 1D image created from a buffer object. See individual <b>imageFunctions</b>(3clc) for more information.</td> </tr> <tr> <td><b>image1d_array_t</b></td> <td>A 1D image array. See individual <b>imageFunctions</b>(3clc) for more information.</td> </tr> <tr> <td><b>sampler_t</b>(3clc)</td> <td>A sampler type.</td> </tr> <tr> <td><b>event_t</b></td> <td>An event. This can be used to identify async copies from global to local memory and vice-versa. See individual <b><a href="/docs/linux/man/3-asynccopyfunctions/">asyncCopyFunctions</a></b>(3clc) for more information.</td> </tr>
</table>

<p>NOTE: The <b>image2d_t</b>, <b>image3d_t</b>, <b>image2d_array_t</b>, <b>image1d_t</b>, <b>image1d_buffer_t</b>, <b>image1d_array_t</b>, and <b>sampler_t</b> types are only defined if the device supports images i.e. <b>CL_DEVICE_IMAGE_SUPPORT</b> is <b>CL_TRUE</b>. See the table for <i>param_name</i> for <b><a href="/docs/linux/man/3-clgetdeviceinfo/">clGetDeviceInfo</a></b>(3clc) for details.</p>
<p>The C99 derived types (arrays, structs, union, function, and pointers), constructed from the built-in data types described in <b>scalarDataTypes</b>(3clc), <b>vectorDataTypes</b>(3clc), and <b>otherDataTypes</b>(3clc) are also supported with certain <b>restrictions</b>(3clc).</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>macroLimits</b>(3clc), <b>scalarDataTypes</b>(3clc), <b>vectorDataTypes</b>(3clc), <b>reservedDataTypes</b>(3clc), <b><a href="/docs/linux/man/3-abstractdatatypes/">abstractDataTypes</a></b>(3clc), <b><a href="/docs/linux/man/3-enums/">enums</a></b>(3clc),</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 199, section 6.1.3 - Other Built-in Data Types</p>
