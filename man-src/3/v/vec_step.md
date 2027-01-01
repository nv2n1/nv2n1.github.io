---
title: "vec_step(3)"
name: "vec_step"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vec_step/"
description: "vec_step – Takes a built-in scalar or vector data type argument and returns an integer value representing the number of elements in the scalar or vector."
---

<p>vec_step – Takes a built-in scalar or vector data type argument and returns an integer value representing the number of elements in the scalar or vector.</p> <h2></h2>
<p><b>int vec_step(gentype<i>n</i> </b><i>a</i><b>);</b></p>
<p><b>int vec_step(char3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(uchar3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(short3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(ushort3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(half3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(int3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(uint3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(long3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(ulong3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(float3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(double3 </b><i>a</i><b>);</b></p>
<p><b>int vec_step(</b><i>type</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>The <b>vec_step</b> built-in function takes a built-in scalar or vector data type argument and returns an integer value representing the number of elements in the scalar or vector.</p>
<p>For all scalar types, <b>vec_step</b> returns 1.</p>
<p>The <b>vec_step</b> built-in functions that take a 3-component vector return 4.</p>
<p><b>vec_step</b> may also take a pure type as an argument, e.g. <b>vec_step</b>(<b>float2</b>)</p>
<p>We use the generic type name <b>gentype</b><b></b><i>n</i> (or <b>gentype</b><b></b><i>m</i>) to indicate the built-in data types <b>char{2|4|8|16}</b>, <b>uchar{2|4|8|16}</b>, <b>short{2|4|8|16}</b>, <b>ushort{2|4|8|16}</b>, <b>int{2|4|8|16}</b>, <b>uint{2|4|8|16}</b>, <b>long{2|4|8|16}</b>, <b>ulong{2|4|8|16}</b>, or <b>float{2|4|8|16}</b> as the type for the arguments unless otherwise stated. We use the generic name <b>ugentype</b><b></b><i>n</i> to indicate the built-in unsigned integer data types. If the <b>double</b> is supported, then <b>gentype</b><b></b><i>n</i> (or <b>gentype</b><b></b><i>m</i>) also indicate the built-in data types <b>double{2|4|8|16}</b>.</p>
<p>The generic type name <b>gentype</b><b></b><i>n</i> (or <b>gentype</b><b></b><i>m</i>) may indicate the data type <b>half{2|4|8|16}</b> if the <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) extension is supported.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>miscVectorFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 282, section 6.12.12 Miscellaneous Vector Functions</p>
