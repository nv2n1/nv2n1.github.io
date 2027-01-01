---
title: "vectorDataTypes(3)"
name: "vectordatatypes"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vectordatatypes/"
description: "Vector_Data_Types – Built-in vector data types."
---

<p>Vector_Data_Types – Built-in vector data types.</p> <h2>DESCRIPTION</h2>
<p>The <b>char</b>, <b>unsigned char</b>, <b>short</b>, <b>unsigned short</b>, <b>integer</b>, <b>unsigned integer</b>, <b>long</b>, <b>unsigned long</b>, and <b>float</b> vector data types are supported. The vector data type is defined with the type name i.e. <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>float</b>, <b>long</b>, or <b>ulong</b> followed by a literal value <i>n</i> that defines the number of elements in the vector. Supported values of <i>n</i> are 2, 3, 4, 8, and 16 for all vector data types.</p>
<p>The built-in vector data types are also declared as appropriate types in the OpenCL API (and header files) that can be used by an application. The following table describes the built-in vector data type in the OpenCL C programming language and the corresponding data type available to the application:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Type in OpenCL Language</b></td> <td><b>Description</b></td> <td><b>API type for application</b></td> </tr> <tr> <td><b>char</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 8-bit signed two's complement integer values.</td> <td><b>cl_char</b><b></b><i>n</i></td> </tr> <tr> <td><b>uchar</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 8-bit unsigned integer values.</td> <td><b>cl_uchar</b><b></b><i>n</i></td> </tr> <tr> <td><b>short</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 16-bit signed two's complement integer values.</td> <td><b>cl_short</b><b></b><i>n</i></td> </tr> <tr> <td><b>ushort</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 16-bit unsigned integer values.</td> <td><b>cl_ushort</b><b></b><i>n</i></td> </tr> <tr> <td><b>int</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 32-bit signed two's complement integer values.</td> <td><b>cl_int</b><b></b><i>n</i></td> </tr> <tr> <td><b>uint</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 32-bit unsigned integer values.</td> <td><b>cl_uint</b><b></b><i>n</i></td> </tr> <tr> <td><b>long</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 64-bit signed two's complement integer values.</td> <td><b>cl_long</b><b></b><i>n</i></td> </tr> <tr> <td><b>ulong</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 64-bit unsigned integer values.</td> <td><b>cl_ulong</b><b></b><i>n</i></td> </tr> <tr> <td><b>float</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 32-bit floating-point values.</td> <td><b>cl_float</b><b></b><i>n</i></td> </tr> <tr> <td><b>double</b><b></b><i>n</i></td> <td>A vector of <i>n</i> 64-bit floating-point values.</td> <td><b>cl_double</b><b></b><i>n</i></td> </tr>
</table>
 <h2>NOTES</h2>
<p>Built-in vector data types are supported by the OpenCL implementation even if the underlying compute device does not support any or all of the vector data types. These are to be converted by the device compiler to appropriate instructions that use underlying built-in types supported natively by the compute device.</p>
<p>The <b>double</b> vector type is an optional type that is supported if <b>CL_DEVICE_DOUBLE_FP_CONFIG</b> for a device is not zero. See <b><a href="/docs/linux/man/3-clgetdeviceinfo/">clGetDeviceInfo</a></b>(3clc).</p> <h2>OPTIONAL HALF FLOATING POINT</h2>
<p>The <b>half</b> floating-point is supported as an optional extension. An application that wants to use <b>half</b> and <b>half</b><b></b><i>n</i> will need to include the <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) directive. This will extended the list of built-in vector and scalar data types to include the following:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Type in OpenCL Language</b></td> <td><b>Description</b></td> <td><b>API type for application</b></td> </tr> <tr> <td><b>half2</b></td> <td>A 2-component half-precision floating-point vector.</td> <td><b>cl_half2</b></td> </tr> <tr> <td><b>half3</b></td> <td>A 3-component half-precision floating-point vector.</td> <td><b>cl_half3</b></td> </tr> <tr> <td><b>half4</b></td> <td>A 4-component half-precision floating-point vector.</td> <td><b>cl_half4</b></td> </tr> <tr> <td><b>half8</b></td> <td>An 8-component half-precision floating-point vector.</td> <td><b>cl_half8</b></td> </tr> <tr> <td><b>half16</b></td> <td>A 16-component half-precision floating-point vector.</td> <td><b>cl_half16</b></td> </tr>
</table>

<p>The relational, equality, logical and logical unary operators can be used with <b>half</b> scalar and <b>half</b><b></b><i>n</i> vector types and shall produce a scalar <b>int</b> and vector <b>short</b><b></b><i>n</i> result respectively.</p>
<p>The OpenCL compiler accepts an h and H suffix on floating point literals, indicating the literal is typed as a <b>half</b>.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>scalarDataTypes</b>(3clc), <b>reservedDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b><a href="/docs/linux/man/3-abstractdatatypes/">abstractDataTypes</a></b>(3clc), <b><a href="/docs/linux/man/3-enums/">enums</a></b>(3clc), <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc), <b><a href="/docs/linux/man/3-cl_khr_fp64/">cl_khr_fp64</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2020 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 198, section 6.1.2 - Built-in Vector Data Types</p>
