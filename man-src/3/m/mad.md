---
title: "mad(3)"
name: "mad"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mad/"
description: "mad – Approximates a * b + c."
---

<p>mad – Approximates a * b + c.</p> <h2></h2>
<p><b>gentype mad(gentype </b><i>a</i><b>, gentype </b><i>b</i><b>, gentype </b><i>c</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p><b>mad</b> approximates <i>a</i> * <i>b</i> + <i>c</i>. Whether or how the product of <i>a</i> * <i>b</i> is rounded and how supernormal or subnormal intermediate products are handled is not defined. <b>mad</b> is intended to be used where speed is preferred over accuracy.</p> <h2>NOTES</h2>
<p>For some usages, e.g. <b>mad</b>(<i>a</i>, <i>b</i>, -<i>a</i>*<i>b</i>), the definition of <b>mad()</b> is loose enough that almost any result is allowed from <b>mad()</b> for some values of <i>a</i> and <i>b</i>.</p>
<p>The vector versions of the math functions operate component-wise. The description is per-component.</p>
<p>The built-in math functions are not affected by the prevailing rounding mode in the calling environment, and always return the same value as they would if called with the round to nearest even rounding mode.</p>
<p>The built-in math functions take scalar or vector arguments. For any specific use of these function, the actual type has to be the same for all arguments and the return type unless otherwise specified.</p>
<p>The generic type name <b>gentype</b> is used to indicate that the function can take <b>float</b>, <b>float2</b>, <b>float3</b>, <b>float4</b>, <b>float8</b>, <b>float16</b>, <b>double</b>, <b>double2</b>, <b>double3</b>, <b>double4</b>, <b>double8</b>, or <b>double16</b> as the type for the arguments.</p>
<p>If extended with <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc), generic type name <b>gentype</b> may indicate <b>half</b> and <b>half{2|3|4|8|16}</b> as arguments and return values.</p>
<p>The generic type name <b>gentypef</b> is used to indicate that the function can take <b>float</b>, <b>float2</b>, <b>float3</b>, <b>float4</b>, <b>float8</b>, or <b>float16</b> as the type for the arguments.</p>
<p>The generic type name <b>gentyped</b> is used to indicate that the function can take <b>double</b>, <b>double2</b>, <b>double3</b>, <b>double4</b>, <b>double8</b>, or <b>double16</b> as the type for the arguments.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>mathFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 244, section 6.12.2 - Math Functions</p>
