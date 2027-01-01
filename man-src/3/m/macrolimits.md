---
title: "macroLimits(3)"
name: "macrolimits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-macrolimits/"
description: "Macros_and_Limits – Macros for math limits."
---

<p>Macros_and_Limits – Macros for math limits.</p> <h2>DESCRIPTION</h2>
<p>The macro names given in the following list must use the values specified. These constant expressions are suitable for use in #if preprocessing directives.</p>

<table> <tr> <td>#define FLT_DIG</td> <td>6</td> </tr> <tr> <td>#define FLT_MANT_DIG</td> <td>24</td> </tr> <tr> <td>#define FLT_MAX_10_EXP</td> <td>+38</td> </tr> <tr> <td>#define FLT_MAX_EXP</td> <td>+128</td> </tr> <tr> <td>#define FLT_MIN_10_EXP</td> <td>-37</td> </tr> <tr> <td>#define FLT_MIN_EXP</td> <td>-125</td> </tr> <tr> <td>#define FLT_RADIX</td> <td>2</td> </tr> <tr> <td>#define FLT_MAX</td> <td>0x1.fffffep127f</td> </tr> <tr> <td>#define FLT_MIN</td> <td>0x1.0p-126f</td> </tr> <tr> <td>#define FLT_EPSILON</td> <td>0x1.0p-23f</td> </tr>
</table>

<p>The macro names given in the following list (available if the double option is supported) must use the values specified. These constant expressions are suitable for use in #if preprocessing directives.</p>

<table> <tr> <td>#define DBL_DIG</td> <td>15</td> </tr> <tr> <td>#define DBL_MANT_DIG</td> <td>53</td> </tr> <tr> <td>#define DBL_MAX_10_EXP</td> <td>+308</td> </tr> <tr> <td>#define DBL_MAX_EXP</td> <td>+1024</td> </tr> <tr> <td>#define DBL_MIN_10_EXP</td> <td>-307</td> </tr> <tr> <td>#define DBL_MIN_EXP</td> <td>-1021</td> </tr> <tr> <td>#define DBL_MAX</td> <td>0x1.fffffffffffffp1023</td> </tr> <tr> <td>#define DBL_MIN</td> <td>0x1.0p-1022</td> </tr> <tr> <td>#define DBL_EPSILON</td> <td>0x1.0p-52</td> </tr>
</table>

<p>The macro names given in the following list must use the values specified. These constant expressions are suitable for use in #if preprocessing directives. An application that wants to use <b>half</b> and <b>half</b><b></b><i>n</i> types will need to include the #pragma OPENCL EXTENSION <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) : enable directive.</p>

<table> <tr> <td>#define HALF_DIG</td> <td>3</td> </tr> <tr> <td>#define HALF_MANT_DIG</td> <td>11</td> </tr> <tr> <td>#define HALF_MAX_10_EXP</td> <td>+4</td> </tr> <tr> <td>#define HALF_MAX_EXP</td> <td>+16</td> </tr> <tr> <td>#define HALF_MIN_10_EXP</td> <td>-4</td> </tr> <tr> <td>#define HALF_MIN_EXP</td> <td>-13</td> </tr> <tr> <td>#define HALF_MAX</td> <td>0x1.ffcp15h</td> </tr> <tr> <td>#define HALF_MIN</td> <td>0x1.0p-14h</td> </tr> <tr> <td>#define HALF_EPSILON</td> <td>0x1.0p-10h</td> </tr>
</table>

<p>The macro names given in the following list must use the values specified. These constant expressions are suitable for use in #if preprocessing directives.</p>

<table> <tr> <td>#define CHAR_BIT</td> <td>8</td> </tr> <tr> <td>#define CHAR_MAX</td> <td>SCHAR_MAX</td> </tr> <tr> <td>#define CHAR_MIN</td> <td>SCHAR_MIN</td> </tr> <tr> <td>#define INT_MAX</td> <td>2147483647</td> </tr> <tr> <td>#define INT_MIN</td> <td>(-2147483647- 1)</td> </tr> <tr> <td>#define LONG_MAX</td> <td>0x7fffffffffffffffL</td> </tr> <tr> <td>#define LONG_MIN</td> <td>(-0x7fffffffffffffffL- 1)</td> </tr> <tr> <td>#define SCHAR_MAX</td> <td>127</td> </tr> <tr> <td>#define SCHAR_MIN</td> <td>(-127 - 1)</td> </tr> <tr> <td>#define SHRT_MAX</td> <td>32767</td> </tr> <tr> <td>#define SHRT_MIN</td> <td>(-32767- 1)</td> </tr> <tr> <td>#define UCHAR_MAX</td> <td>255</td> </tr> <tr> <td>#define USHRT_MAX</td> <td>65535</td> </tr> <tr> <td>#define UINT_MAX</td> <td>0xffffffff</td> </tr> <tr> <td>#define ULONG_MAX</td> <td>0xffffffffffffffffUL</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>mathFunctions</b>(3clc), <b>mathConstants</b>(3clc), <b><a href="/docs/linux/man/3-fp_contract/">FP_CONTRACT</a></b>(3clc), <b>scalarDataTypes</b>(3clc), <b>vectorDataTypes</b>(3clc), <b>reservedDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 252, section 6.12.2.1 - Floating-point macros and pragmas</p>
