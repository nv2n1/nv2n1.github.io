---
title: "mathConstants(3)"
name: "mathconstants"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mathconstants/"
description: "Symbolic_Math_Constants – The following symbolic constants are available."
---

<p>Symbolic_Math_Constants – The following symbolic constants are available.</p> <h2>BUILT-IN MATH CONSTANTS</h2>
<p>The following symbolic constants are available. Their values are of type <b>float</b> and are accurate within the precision of a single precision floating-point number.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Constant Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>MAXFLOAT</td> <td>Value of maximum non-infinite single-precision floating-point number.</td> </tr> <tr> <td>HUGE_VALF</td> <td>A positive float constant expression. <b>HUGE_VALF</b> evaluates to +infinity. Used as an error value returned by the <b>mathFunctions</b>(3clc).</td> </tr> <tr> <td>INFINITY</td> <td>A constant expression of type <b>float</b> representing positive or unsigned infinity.</td> </tr> <tr> <td>NAN</td> <td>A constant expression of type <b>float</b> representing a quiet NaN.</td> </tr>
</table>

<p>If double precision is supported by the device, the following symbolic constant will also be available:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Constant Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>HUGE_VAL</td> <td> A positive double constant expression. <b>HUGE_VAL</b> evaluates to +infinity. Used as an error value returned by the built-in math functions.</td> </tr>
</table>

<p>The following constants are also available. They are of type <b>float</b> and are accurate within the precision of the <b>float</b> type.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Constant Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>M_E_F</td> <td>Value of e</td> </tr> <tr> <td>M_LOG2E_F</td> <td>Value of log&lt;sub&gt;2&lt;/sub&gt;e</td> </tr> <tr> <td>M_LOG10E_F</td> <td>Value of log&lt;sub&gt;10&lt;/sub&gt;e</td> </tr> <tr> <td>M_LN2_F</td> <td>Value of log&lt;sub&gt;e&lt;/sub&gt;2</td> </tr> <tr> <td>M_LN10_F</td> <td>Value of log&lt;sub&gt;e&lt;/sub&gt;10</td> </tr> <tr> <td>M_PI_F</td> <td>Value of pi</td> </tr> <tr> <td>M_PI_2_F</td> <td>Value of pi / 2</td> </tr> <tr> <td>M_PI_4_F</td> <td>Value of pi / 4</td> </tr> <tr> <td>M_1_PI_F</td> <td>Value of 1 / pi</td> </tr> <tr> <td>M_2_PI_F</td> <td>Value of 2 / pi</td> </tr> <tr> <td>M_2_SQRTPI_F</td> <td>Value of 2 / (square root of pi)</td> </tr> <tr> <td>M_SQRT2_F</td> <td>Value of square root of 2</td> </tr> <tr> <td>M_SQRT1_2_F</td> <td>Value of 1 / (square root of 2)</td> </tr>
</table>

<p>If double precision is supported by the device, the following macros and constants are also available. They are of type <b>double</b> and are accurate within the precision of the <b>double</b> type.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Constant Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>M_E</td> <td>Value of e</td> </tr> <tr> <td>M_LOG2E</td> <td>Value of log&lt;sub&gt;2&lt;/sub&gt;e</td> </tr> <tr> <td>M_LOG10E</td> <td>Value of log&lt;sub&gt;10&lt;/sub&gt;e</td> </tr> <tr> <td>M_LN2</td> <td>Value of log&lt;sub&gt;e&lt;/sub&gt;2</td> </tr> <tr> <td>M_LN10</td> <td>Value of log&lt;sub&gt;e&lt;/sub&gt;10</td> </tr> <tr> <td>M_PI</td> <td>Value of pi</td> </tr> <tr> <td>M_PI_2</td> <td>Value of pi / 2</td> </tr> <tr> <td>M_PI_4</td> <td>Value of pi / 4</td> </tr> <tr> <td>M_1_PI</td> <td>Value of 1 / pi</td> </tr> <tr> <td>M_2_PI</td> <td>Value of 2 / pi</td> </tr> <tr> <td>M_2_SQRTPI</td> <td>Value of 2 / (square root of pi)</td> </tr> <tr> <td>M_SQRT2</td> <td>Value of square root of 2</td> </tr> <tr> <td>M_SQRT1_2</td> <td>Value of 1 / (square root of 2)</td> </tr>
</table>

<p>The following constants are also available. They are of type <b>half</b> and are accurate within the precision of the <b>half</b> type. An application that wants to use <b>half</b> and <b>half</b><b></b><i>n</i> types will need to include the #pragma OPENCL EXTENSION <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) : enable directive.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Constant</b></td> <td><b>Description</b></td> </tr> <tr> <td>M_E_H</td> <td>Value of e</td> </tr> <tr> <td>M_LOG2E_H</td> <td>Value of log&lt;sub&gt;2&lt;/sub&gt;e</td> </tr> <tr> <td>M_LOG10E_H</td> <td>Value of log&lt;sub&gt;10&lt;/sub&gt;e</td> </tr> <tr> <td>M_LN2_H</td> <td>Value of log&lt;sub&gt;e&lt;/sub&gt;2</td> </tr> <tr> <td>M_LN10_H</td> <td>Value of log&lt;sub&gt;e&lt;/sub&gt;10</td> </tr> <tr> <td>M_PI_H</td> <td>Value of pi</td> </tr> <tr> <td>M_PI_2_H</td> <td>Value of pi / 2</td> </tr> <tr> <td>M_PI_4_H</td> <td>Value of pi / 4</td> </tr> <tr> <td>M_1_PI_H</td> <td>Value of 1 / pi</td> </tr> <tr> <td>M_2_PI_H</td> <td>Value of 2 / pi</td> </tr> <tr> <td>M_2_SQRTPI_H</td> <td>Value of 2 / (square root of pi)</td> </tr> <tr> <td>M_SQRT2_H</td> <td>Value of square root of 2</td> </tr> <tr> <td>M_SQRT1_2_H</td> <td>Value of 1 / (square root of 2)</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>mathFunctions</b>(3clc), <b><a href="/docs/linux/man/3-fp_contract/">FP_CONTRACT</a></b>(3clc), <b>macroLimits</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 251, section 6.12.2 - Table at end of Math Functions</p>
