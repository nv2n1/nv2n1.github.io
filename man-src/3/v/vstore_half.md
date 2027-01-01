---
title: "vstore_half(3)"
name: "vstore_half"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vstore_half/"
description: "vstore_half – Convert float to half and write to a pointer to memory."
---

<p>vstore_half – Convert float to half and write to a pointer to memory.</p> <h2></h2>
<p><b>void vstore_half(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rte</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtz</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtp</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtn</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __global half *</b><i>p</i><b>);</b></p> <h2></h2>
<p><b>void vstore_half(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rte</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtz</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtp</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtn</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __local half *</b><i>p</i><b>);</b></p> <h2></h2>
<p><b>void vstore_half(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rte</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtz</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtp</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p>
<p><b>void vstore_half_<i>rtn</i>(float </b><i>data</i><b>, size_t </b><i>offset</i><b>, __private half *</b><i>p</i><b>);</b></p> <h3></h3>
<table> <tr> <td>If the optional double is supported, you may use <b>double</b> instead of <b>float</b>.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The <b>float</b> (or <b>double</b> if optional double is supported) value given by <i>data</i> is first converted to a half value using the appropriate rounding mode. The half value is then written to address computed as (<i>p</i> + <i>offset</i>). The address computed as (<i>p</i> + <i>offset</i>) must be 16-bit aligned.</p>
<p><b>vstore_half</b> uses the current rounding mode. The default current rounding mode is round to nearest even.</p> <h2>NOTES</h2>
<p>Vector Data Load and Store Functions allow you to read and write vector types from a pointer to memory.</p>
<p>The generic type <b>gentype</b> is used to indicate the built-in data types <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>float</b>, or <b>double</b>.</p>
<p>The generic type name <b>gentype</b><b></b><i>n</i> represents <i>n</i>-element vectors of <b>gentype</b> elements. The suffix <i>n</i> is also used in the function names (i.e. <b>vload</b><b></b><i>n</i>, <b>vstore</b><b></b><i>n</i>, etc.), where <i>n</i> = 2, 3, 4, 8, or 16.</p>
<p>The results of vector data load and store functions are undefined if the address being read from or written to is not correctly aligned. The pointer argument <i>p</i> can be a pointer to <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc), <b>local</b>(3clc), or <b>private</b>(3clc) memory for store functions. The pointer argument <i>p</i> can be a pointer to __global, __local, <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) or __private memory for load functions.</p> <h2>SPECIFICATION</h2>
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
