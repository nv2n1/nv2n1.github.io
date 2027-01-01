---
title: "commonMax(3)"
name: "commonmax"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commonmax/"
description: "max – Returns the greater of two values."
---

<p>max – Returns the greater of two values.</p> <h2></h2>
<p><b>gentype max(gentype </b><i>x</i><b>, gentype </b><i>y</i><b>);</b></p>
<p><b>gentypef max(gentypef </b><i>x</i><b>, float </b><i>y</i><b>);</b></p>
<p><b>gentyped max(gentyped </b><i>x</i><b>, double </b><i>y</i><b>);</b></p> <h3></h3>
<table> <tr> <td><b>gentype</b> <b>max</b> (<b>gentype</b> <i>x</i>, <b>half</b> <i>y</i>) // if half extension enabled</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p><b>max</b> returns <i>y</i> if <i>x</i> &lt; <i>y</i>, otherwise it returns <i>x</i>. If <i>x</i> and <i>y</i> are infinite or NaN, the return values are undefined.</p> <h2>NOTES</h2>
<p>The generic type name <b>gentype</b> is used to indicate that the function can take <b>float</b>, <b>float2</b>, <b>float3</b>, <b>float4</b>, <b>float8</b>, <b>float16</b>, <b>double</b>, <b>double2</b>, <b>double3</b>, <b>double4</b>, <b>double8</b>, or <b>double16</b> as the type for the arguments.</p>
<p>The generic type name <b>gentypef</b> is used to indicate that the function can take <b>float</b>, <b>float2</b>, <b>float3</b>, <b>float4</b>, <b>float8</b>, or <b>float16</b> as the type for the arguments.</p>
<p>The generic type name <b>gentyped</b> is used to indicate that the function can take <b>double</b>, <b>double2</b>, <b>double3</b>, <b>double4</b>, <b>double8</b>, or <b>double16</b> as the type for the arguments.</p>
<p>The built-in common functions are implemented using the round to nearest even rounding mode.</p>
<p>If extended with <b>cl_khr_fp16</b>(3clc), generic type name <b>gentype</b> may indicate <b>half</b> and <b>half{2|3|4|8|16}</b> as arguments and return values.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>commonFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 260, section 6.12.4 - Common Functions</p>
