---
title: "vloada_halfn(3)"
name: "vloada_halfn"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vloada_halfn/"
description: "vloada_halfn – Read half float vector from a pointer to memory."
---

<p>vloada_halfn – Read half float vector from a pointer to memory.</p> <h2></h2>
<p><b>floatn vloada_half<i>n</i>(size_t </b><i>offset</i><b>, const __global half *</b><i>p</i><b>);</b></p>
<p><b>floatn vloada_half<i>n</i>(size_t </b><i>offset</i><b>, const __local half *</b><i>p</i><b>);</b></p>
<p><b>floatn vloada_half<i>n</i>(size_t </b><i>offset</i><b>, const __constant half *</b><i>p</i><b>);</b></p>
<p><b>floatn vloada_half<i>n</i>(size_t </b><i>offset</i><b>, const __private half *</b><i>p</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>For n = 1, 2, 4, 8 and 16 read sizeof(<b>half</b><b></b><i>n</i>) bytes of data from address (<i>p</i> + (<i>offset</i> * <i>n</i>)). The data read is interpreted as a <b>half</b><b></b><i>n</i> value. The <b>half</b><b></b><i>n</i> value read is converted to a <b>float</b><b></b><i>n</i> value and the <b>float</b><b></b><i>n</i> value is returned.</p>
<p>The address computed as (<i>p</i> + (<i>offset</i> * <i>n</i>)) must be aligned to sizeof(<b>half</b><b></b><i>n</i>) bytes.</p>
<p>For <i>n</i> = 3, <b>vloada_half3</b> reads a <b>half3</b> from address (<i>p</i> + (<i>offset</i> * 4)) and returns a <b>float3</b>. The address computed as (<i>p</i> + (<i>offset</i> * 4)) must be aligned to sizeof (<b>half</b>) * 4 bytes.</p> <h2>NOTES</h2>
<p>Vector Data Load and Store Functions allow you to read and write vector types from a pointer to memory.</p>
<p>The generic type <b>gentype</b> is used to indicate the built-in data types <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>float</b>, or <b>double</b>.</p>
<p>The generic type name <b>gentype</b><b></b><i>n</i> represents <i>n</i>-element vectors of <b>gentype</b> elements. The suffix <i>n</i> is also used in the function names (i.e. <b>vload</b><b></b><i>n</i>, <b>vstore</b><b></b><i>n</i>, etc.), where <i>n</i> = 2, 3, 4, 8, or 16.</p>
<p>The results of vector data load and store functions are undefined if the address being read from or written to is not correctly aligned. The pointer argument <i>p</i> can be a pointer to <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc), <b>local</b>(3clc), or <b>private</b>(3clc) memory for store functions. The pointer argument <i>p</i> can be a pointer to __global, __local, <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) or __private memory for load functions.</p>
<p>In addition <b>vloada_half3</b> reads <i>x</i>, <i>y</i>, <i>z</i> components from address (<i>p</i> + (<i>offset</i> * 4)) into a 3- component vector.</p> <h2>SPECIFICATION</h2>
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
