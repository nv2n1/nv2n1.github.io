---
title: "async_work_group_strided_copy(3)"
name: "async_work_group_strided_copy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-async_work_group_strided_copy/"
description: "async_work_group_strided_copy – Performs an async gather of num_elements gentype elements from source to destination."
---

<p>async_work_group_strided_copy – Performs an async gather of num_elements gentype elements from source to destination.</p> <h2></h2>
<p><b>event_t async_work_group_strided_copy(__local gentype *</b><i>dst</i><b>, const __global gentype *</b><i>src</i><b>, size_t </b><i>num_gentypes</i><b>, size_t </b><i>src_stride</i><b>, event_t </b><i>event</i><b>);</b></p>
<p><b>event_t async_work_group_strided_copy(__global gentype *</b><i>dst</i><b>, const __local gentype *</b><i>src</i><b>, size_t </b><i>num_gentypes</i><b>, size_t </b><i>dst_stride</i><b>, event_t </b><i>event</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>The OpenCL C programming language implements these functions that provide asynchronous copies between global and local memory and a prefetch from global memory.</p>
<p>Perform an async gather of <i>num_gentypes</i> <b>gentype</b> elements from <i>src</i> to <i>dst</i>. The <i>src_stride</i> is the stride in elements for each <b>gentype</b> element read from <i>src</i>. The <i>dst_stride</i> is the stride in elements for each <b>gentype</b> element written to <i>dst</i>. The async gather is performed by all work-items in a work-group.</p>
<p>This built-in function must therefore be encountered by all work-items in a work-group executing the kernel with the same argument values; otherwise the results are undefined.</p>
<p>Returns an event object that can be used by <b>wait_group_events</b>(3clc) to wait for the async copy to finish. The <i>event</i> argument can also be used to associate the <b>async_work_group_strided_copy</b> with a previous async copy allowing an event to be shared by multiple async copies; otherwise <i>event</i> should be zero.</p>
<p>If <i>event</i> argument is non-zero, the event object supplied in <i>event</i> argument will be returned.</p>
<p>This function does not perform any implicit synchronization of source data such as using a <b><a href="/docs/linux/man/3-barrier/">barrier</a></b>(3clc) before performing the copy.</p>
<p>The behavior of <b>async_work_group_strided_copy</b> is undefined if <i>src_stride</i> or <i>dst_stride</i> is 0, or if the <i>src_stride</i> or <i>dst_stride</i> values cause the <i>src</i> or <i>dst</i> pointers to exceed the upper bounds of the address space during the copy.</p> <h2>NOTES</h2>
<p>The generic type name <b>gentype</b> indicates the built-in data types <b>char</b>, <b>char{2|3|4|8|16}</b>, <b>uchar</b>, <b>uchar{2|3|4|8|16}</b>, <b>short</b>, <b>short{2|3|4|8|16}</b>, <b>ushort</b>, <b>ushort{2|3|4|8|16}</b>, <b>int</b>, <b>int{2|3|4|8|16}</b>, <b>uint</b>, <b>uint{2|3|4|8|16}</b>, <b>long</b>, <b>long{2|3|4|8|16}</b>, <b>ulong</b>, <b>ulong{2|3|4|8|16}</b> or <b>float</b>, <b>float{2|3|4|8|16}</b> as the type for the arguments unless otherwise stated.</p>
<p>Optionally, generic type name <b>gentype</b> may indicate <b>double</b> and <b>double{2|3|4|8|16}</b> as arguments and return values. If extended with <b>cl_khr_fp16</b>(3clc), generic type name <b>gentype</b> may indicate <b>half</b> and <b>half{2|3|4|8|16}</b> as arguments and return values.</p>
<p><b>async_work_group_copy</b> and <b>async_work_group_strided_copy</b> for 3-component vector types behave as <b>async_work_group_copy</b> and <b>async_work_group_strided_copy</b> respectively for 4-component vector types.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>asyncCopyFunctions</b>(3clc), <b>wait_group_events</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 276, section 6.12.10 - Async Copies from Global to Local Memory...</p>
