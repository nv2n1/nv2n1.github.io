---
title: "vstorea_halfn(3)"
name: "vstorea_halfn"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vstorea_halfn/"
description: "vstorea_halfn – Convert float vector to half vector and write to a pointer to memory."
---

<p>vstorea_halfn – Convert float vector to half vector and write to a pointer to memory.</p> <h2></h2>
<p><b>void vstorea_half<i>n</i>(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rte(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtz(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtp(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtn(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p> <h2></h2>
<p><b>void vstorea_half<i>n</i>(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rte(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtz(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtp(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtn(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p> <h2></h2>
<p><b>void vstorea_half<i>n</i>(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rte(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n</i>_rtz(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n_rtp</i>(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstorea_half<i>n_rtn</i>(floatn </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p> <h3></h3>
<table> <tr> <td>If the optional double is supported, you may use <b>double</b><b></b><i>n</i> instead of <b>float</b><b></b><i>n</i>.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The <b>float</b><b></b><i>n</i> (or <b>double</b><b></b><i>n</i> if optional double is supported) value igiven by <i>data</i> is converted to a <b>half</b><b></b><i>n</i> value using the appropriate rounding mode.</p>
<p>For <i>n</i> = 1, 2, 4, 8 and 16, the <b>half</b><b></b><i>n</i> value is written to the address computed as (<i>p</i> + (<i>offset</i> * <i>n</i>)). The address computed as (<i>p</i> + (<i>offset</i> * <i>n</i>)) must be aligned to sizeof (half<i>n</i>) bytes.</p>
<p>For <i>n</i> = 3, the <b>half3</b> value is written to the address computed as (<i>p</i> + (<i>offset</i> * 4)). The address computed as (<i>p</i> + (<i>offset</i> * 4)) must be aligned to sizeof (half) * 4 bytes.</p>
<p><b>vstorea_half</b><b></b><i>n</i> uses the default rounding mode. The default rounding mode is round to the nearest even.</p>
<p>An application that wants to use <b>half</b> and <b>half</b><b></b><i>n</i> types will need to include the #pragma OPENCL EXTENSION <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) : enable directive.</p> <h2>NOTES</h2>
<p>Vector Data Load and Store Functions allow you to read and write vector types from a pointer to memory.</p>
<p>The generic type <b>gentype</b> is used to indicate the built-in data types <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>float</b>, or <b>double</b>.</p>
<p>The generic type name <b>gentype</b><b></b><i>n</i> represents <i>n</i>-element vectors of <b>gentype</b> elements. The suffix <i>n</i> is also used in the function names (i.e. <b>vload</b><b></b><i>n</i>, <b>vstore</b><b></b><i>n</i>, etc.), where <i>n</i> = 2, 3, 4, 8, or 16.</p>
<p>The results of vector data load and store functions are undefined if the address being read from or written to is not correctly aligned. The pointer argument <i>p</i> can be a pointer to <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc), <b>local</b>(3clc), or <b>private</b>(3clc) memory for store functions. The pointer argument <i>p</i> can be a pointer to __global, __local, <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) or __private memory for load functions.</p>
<p><b>vstorea_half3</b> writes <i>x</i>, <i>y</i>, <i>z</i> components from a 3-component vector to address (<i>p</i> + (<i>offset</i> * 4)).</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>vectorDataLoadandStoreFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 267, section 6.12.7 - Vector Data Load and Store Functions</p>
