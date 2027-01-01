---
title: "shuffle(3)"
name: "shuffle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shuffle/"
description: "shuffle – Constructs a permutation of elements from one (or two) input vectors."
---

<p>shuffle – Constructs a permutation of elements from one (or two) input vectors.</p> <h2></h2>
<p><b>gentypen shuffle(gentype<i>m</i> </b><i>x</i><b>, ugentype<i>n</i> </b><i>mask</i><b>);</b></p>
<p><b>gentypen shuffle2(gentype<i>m</i> </b><i>x</i><b>, gentype<i>m</i> </b><i>y</i><b>, ugentype<i>n</i> </b><i>mask</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>The <b>shuffle</b> and <b>shuffle2</b> built-in functions construct a permutation of elements from one or two input vectors respectively that are of the same type, returning a vector with the same element type as the input and length that is the same as the shuffle mask. The size of each element in the <i>mask</i> must match the size of each element in the result. For <b>shuffle</b>, only the <b><a href="/docs/linux/man/3-ilogb/">ilogb</a></b>(3clc)(2<i>m</i>-1) least significant bits of each <i>mask</i> element are considered. For <b>shuffle2</b>, only the <b><a href="/docs/linux/man/3-ilogb/">ilogb</a></b>(3clc)(2<i>m</i>-1)+1 least significant bits of each <i>mask</i> element are considered. Other bits in the <i>mask</i> shall be ignored.</p>
<p>The elements of the input vectors are numbered from left to right across one or both of the vectors. For this purpose, the number of elements in a vector is given by <b>vec_step</b>(3clc)(gentype<i>m</i>). The shuffle <i>mask</i> operand specifies, for each element of the result vector, which element of the one or two input vectors the result element gets.</p>
<p>We use the generic type name <b>gentype</b><b></b><i>n</i> (or <b>gentype</b><b></b><i>m</i>) to indicate the built-in data types <b>char{2|4|8|16}</b>, <b>uchar{2|4|8|16}</b>, <b>short{2|4|8|16}</b>, <b>ushort{2|4|8|16}</b>, <b>int{2|4|8|16}</b>, <b>uint{2|4|8|16}</b>, <b>long{2|4|8|16}</b>, <b>ulong{2|4|8|16}</b>, or <b>float{2|4|8|16}</b> as the type for the arguments unless otherwise stated. We use the generic name <b>ugentype</b><b></b><i>n</i> to indicate the built-in unsigned integer data types. If the <b>double</b> is supported, then <b>gentype</b><b></b><i>n</i> (or <b>gentype</b><b></b><i>m</i>) also indicate the built-in data types <b>double{2|4|8|16}</b>.</p>
<p>The generic type name <b>gentype</b><b></b><i>n</i> (or <b>gentype</b><b></b><i>m</i>) may indicate the data type <b>half{2|4|8|16}</b> if the <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) extension is supported.</p> <h3>Example</h3>
<table> <tr> <td>uint4 mask = (uint4)(3, 2, 1, 0); float4 a; float4 r = shuffle(a, mask); // r.s0123 = a.wzyx uint8 mask = (uint8)(0, 1, 2, 3, 4, 5, 6, 7); float4 a, b; float8 r = shuffle2(a, b, mask); // r.s0123 = a.xyzw // r.s4567 = b.xyzw uint4 mask; float8 a; float4 b; b = shuffle(a, mask);</td> </tr>
</table>

<p>Examples that are not valid are:</p>
<table> <tr> <td>uint8 mask; short16 a; short8 b; b = shuffle(a, mask);</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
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
