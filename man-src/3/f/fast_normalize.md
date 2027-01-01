---
title: "fast_normalize(3)"
name: "fast_normalize"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fast_normalize/"
description: "fast_normalize – Normal vector length 1."
---

<p>fast_normalize – Normal vector length 1.</p> <h2></h2>
<p><b>floatn fast_normalize(floatn </b><i>p</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Returns a vector in the same direction as <i>p</i> but with a length of 1. <b>fast_normalize</b> is computed as:</p>
 <pre><i>p</i> * <b>sqrt</b>(3clc)(<i>p.x</i>2 + <i>p.y</i>2 +...)</pre> <p>The result shall be within 8192 ulps error from the infinitely precise result of:</p>
 <pre>if ( <b>any</b>(3clc)(<i>p</i> == 0.0f))
<i>result = p</i>;
else
<i>result = p</i> /  <b>sqrt</b>(3clc)(<i>p.x</i>2 + <i>p.y</i>2 +...);</pre> <p>with the following exceptions:</p>

<p>1.If the sum of squares is greater than <b>FLT_MAX</b> then the value of the floating-point values in the result vector are undefined.</p>

<p>2.If the sum of squares is less than <b>FLT_MIN</b> then the implementation may return back <i>p</i>.</p>

<p>3.If the device is in 'denorms are flushed to zero' mode, individual operand elements with magnitude less than <b><a href="/docs/linux/man/3-sqrt/">sqrt</a></b>(3clc)(<b>FLT_MIN</b>) may be flushed to zero before proceeding with the calculation.</p> <h2>NOTES</h2>
<p>Built-in geometric functions operate component-wise. The description is per-component. <b>float</b><b></b><i>n</i> is <b>float</b>, <b>float2</b>, <b>float3</b>, or <b>float4</b> and <b>double</b><b></b><i>n</i> is <b>double</b>, <b>double2</b>, <b>double3</b>, or <b>double4</b>. The built-in geometric functions are implemented using the round to nearest even rounding mode.</p>
<p>The geometric functions can be implemented using contractions such as <b>mad</b>(3clc) or <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc).</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>geometricFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 262, section 6.12.5 - Geometric Functions</p>
