---
title: "vstoren(3)"
name: "vstoren"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vstoren/"
description: "vstoren – Write sizeof bytes (gentypen) to memory."
---

<p>vstoren – Write sizeof bytes (gentypen) to memory.</p> <h2></h2>
<p><b>void vstore<i>n</i>(gentype<i>n</i> </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global gentype *</b><i>p</i><b>);</b></p>
<p><b>void vstore<i>n</i>(gentype<i>n</i> </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local gentype *</b><i>p</i><b>);</b></p>
<p><b>void vstore<i>n</i>(gentype<i>n</i> </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private gentype *</b><i>p</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Write <b>sizeof(</b><b></b><b>gentype</b><b></b><i>n</i><b>)</b> bytes given by <i>data</i> to address (<i>p</i> + (<i>offset</i> * <i>n</i>)). The address computed as (<i>p</i> + (<i>offset</i> * <i>n</i>)) must be 8-bit aligned if <b>gentype</b> is <b>char</b> or <b>uchar</b>; 16-bit aligned if <b>gentype</b> is <b>short</b>, <b>ushort</b>, or <b>half</b>; 32-bit aligned if <b>gentype</b> is <b>int</b>, <b>uint</b>, or <b>float</b>; 64-bit aligned if <b>gentype</b> is <b>long</b> or <b>ulong</b>.</p> <h2>NOTES</h2>
<p>Vector Data Load and Store Functions allow you to read and write vector types from a pointer to memory.</p>
<p>The generic type <b>gentype</b> is used to indicate the built-in data types <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>float</b>, or <b>double</b>.</p>
<p>The generic type name <b>gentype</b><b></b><i>n</i> represents <i>n</i>-element vectors of <b>gentype</b> elements. The suffix <i>n</i> is also used in the function names (i.e. <b>vload</b><b></b><i>n</i>, <b>vstore</b><b></b><i>n</i>, etc.), where <i>n</i> = 2, 3, 4, 8, or 16.</p>
<p>The results of vector data load and store functions are undefined if the address being read from or written to is not correctly aligned. The pointer argument <i>p</i> can be a pointer to <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc), <b>local</b>(3clc), or <b>private</b>(3clc) memory for store functions. The pointer argument <i>p</i> can be a pointer to __global, __local, <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) or __private memory for load functions.</p>
<p>When extended by the <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) extension, the generic type <b>gentype</b><b></b><i>n</i> is extended to include <b>half</b>, <b>half2</b>, <b>half3</b>, <b>half4</b>, <b>half8</b>, and <b>half16</b>.</p>
<p><b>vstore3</b>, and <b>vstore_half3</b> write <i>x</i>, <i>y</i>, <i>z</i> components from a 3-component vector to address (<i>p</i> + (<i>offset</i> * 3)).</p> <h2>SPECIFICATION</h2>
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
