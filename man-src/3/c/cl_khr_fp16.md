---
title: "cl_khr_fp16(3)"
name: "cl_khr_fp16"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_fp16/"
description: "cl_khr_fp16 – Optional half floating-point support."
---

<p>cl_khr_fp16 – Optional half floating-point support.</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION cl_khr_fp16 : enable</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>This extension adds support for half scalar and vector types as built-in types that can be used for arithmetic operations, conversions, etc. An application that wants to use <b>half</b> and <b>half</b><b></b><i>n</i> types will need to include the directive shown above.</p>
<p>The list of built-in scalar and vector data types are extended to include the types in the table below.</p>
<p>The built-in vector data types for <b>halfn</b> are also declared as appropriate types in the OpenCL API (and header files) that can be used by an application. The following table describes the built-in vector data types for <b>half</b><b></b><i>n</i> as defined in the OpenCL C programming language and the corresponding data type available to the application:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Type in OpenCL Language</b></td> <td><b>Description</b></td> <td><b>API type for application</b></td> </tr> <tr> <td>half2</td> <td>2-component half-precision floating-point vector</td> <td>cl_half2</td> </tr> <tr> <td>half3</td> <td>3-component half-precision floating-point vector</td> <td>cl_half3</td> </tr> <tr> <td>half4</td> <td>4-component half-precision floating-point vector</td> <td>cl_half4</td> </tr> <tr> <td>half8</td> <td>8-component half-precision floating-point vector</td> <td>cl_half8</td> </tr> <tr> <td>half16</td> <td>16-component half-precision floating-point vector</td> <td>cl_half16</td> </tr>
</table>

<p>The relational, equality, logical and logical unary <b>operators</b>(3clc) can be used with <b>half</b> scalar and <b>half</b><b></b><i>n</i> vector types and shall produce a scalar <b>int</b> and vector <b>short</b><b></b><i>n</i> result respectively.</p>
<p>The OpenCL compiler accepts <b>an</b> h <b>and</b> H suffix on floating point literals, indicating the literal is typed as a <b>half</b>.</p>
<p>The macro names given in the following list must use the values specified. These constant expressions are suitable for use in <b>#if</b> preprocessing directives.</p>
<p>The following table also describes the corresponding macro names available to the application.</p>
<table> <tr> <td><b>Macro in OpenCL Language</b></td> <td><b>value</b></td> <td><b>Macro for application</b></td> </tr> <tr> <td>#define HALF_DIG</td> <td>3</td> <td><b>HALF_DIG</b></td> </tr> <tr> <td>#define HALF_MANT_DIG</td> <td>11</td> <td><b>HALF_MANT_DIG</b></td> </tr> <tr> <td>#define HALF_MAX_10_EXP</td> <td>+4</td> <td><b>HALF_MAX_10_EXP</b></td> </tr> <tr> <td>#define HALF_MAX_EXP</td> <td>+16</td> <td><b>HALF_MAX_EXP</b></td> </tr> <tr> <td>#define HALF_MIN_10_EXP</td> <td>-4</td> <td><b>HALF_MIN_10_EXP</b></td> </tr> <tr> <td>#define HALF_MIN_EXP</td> <td>-13</td> <td><b>HALF_MIN_EXP</b></td> </tr> <tr> <td>#define HALF_RADIX</td> <td>2</td> <td><b>HALF_RADIX</b></td> </tr> <tr> <td>#define HALF_MAX</td> <td>0x1.ffcp15h</td> <td><b>HALF_MAX</b></td> </tr> <tr> <td>#define HALF_MIN</td> <td>0x1.0p-14h</td> <td><b>HALF_MIN</b></td> </tr> <tr> <td>#define HALF_EPSILON</td> <td>0x1.0p-10h</td> <td><b>HALF_EPSILON</b></td> </tr>
</table>

<p>The following constants are also available. They are of type <b>half</b> and are accurate within the precision of the <b>half</b> type.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Constant</b></td> <td><b>Description</b></td> </tr> <tr> <td>M_E_H</td> <td>Value of e</td> </tr> <tr> <td>M_LOG2E_H</td> <td>Value of log2 e</td> </tr> <tr> <td>M_LOG10E_H</td> <td>Value of log10 e</td> </tr> <tr> <td>M_LN2_H</td> <td>Value of ln 2</td> </tr> <tr> <td>M_LN10_H</td> <td>Value of ln 10</td> </tr> <tr> <td>M_PI_H</td> <td>Value of π</td> </tr> <tr> <td>M_PI_2_H</td> <td>Value of π / 2</td> </tr> <tr> <td>M_PI_4_H</td> <td>Value of π / 4</td> </tr> <tr> <td>M_1_PI_H</td> <td>Value of 1 / π</td> </tr> <tr> <td>M_2_PI_H</td> <td>Value of 2 / π</td> </tr> <tr> <td>M_2_SQRTPI_H</td> <td>Value of 2 / √π</td> </tr> <tr> <td>M_SQRT2_H</td> <td>Value of √2</td> </tr> <tr> <td>M_SQRT1_2_H</td> <td>Value of 1 / √2</td> </tr>
</table>

<p>Ann application may query the configuration information using the op-code <b>CL_DEVICE_HALF_FP_CONFIG</b> with <b>clGetDeviceInfo</b>(3clc) for an OpenCL device that supports half precision floating-point.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>clGetDeviceInfo</b>(3clc), <b>mathFunctions</b>(3clc), <b>commonFunctions</b>(3clc), <b>geometricFunctions</b>(3clc), <b>relationalFunctions</b>(3clc), <b>vectorDataLoadandStoreFunctions</b>(3clc), <b>asyncCopyFunctions</b>(3clc), <b>imageFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 14, section 9.5 - Half Floating-Point</p>
