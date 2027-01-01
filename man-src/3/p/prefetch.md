---
title: "prefetch(3)"
name: "prefetch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-prefetch/"
description: "prefetch – Prefetch bytes into the global cache."
---

<p>prefetch – Prefetch bytes into the global cache.</p> <h2></h2>
<p><b>void prefetch(const __global gentype *</b><i>p</i><b>, size_t </b><i>num_gentypes</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Prefetch <i>num_gentypes</i> * sizeof(<b>gentype</b>) bytes into the global cache. The prefetch instruction is applied to a work-item in a work-group and does not affect the functional behavior of the kernel.</p> <h2>NOTES</h2>
<p>The generic type name <b>gentype</b> indicates the built-in data types <b>char</b>, <b>char{2|3|4|8|16}</b>, <b>uchar</b>, <b>uchar{2|3|4|8|16}</b>, <b>short</b>, <b>short{2|3|4|8|16}</b>, <b>ushort</b>, <b>ushort{2|3|4|8|16}</b>, <b>int</b>, <b>int{2|3|4|8|16}</b>, <b>uint</b>, <b>uint{2|3|4|8|16}</b>, <b>long</b>, <b>long{2|3|4|8|16}</b>, <b>ulong</b>, <b>ulong{2|3|4|8|16}</b>, <b>float</b>, <b>float{2|3|4|8|16}</b>, or <b>double</b>, <b>double{2|3|4|8|16}</b> as the type for the arguments unless otherwise stated.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-asynccopyfunctions/">asyncCopyFunctions</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 276, section 6.12.10 - Async Copies from Global to Local Memory...</p>
