---
title: "mem_fence(3)"
name: "mem_fence"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mem_fence/"
description: "mem_fence – Orders loads and stores of a work-item executing a kernel."
---

<p>mem_fence – Orders loads and stores of a work-item executing a kernel.</p> <h2></h2>
<p><b>void mem_fence(cl_mem_fence_flags </b><i>flags</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Orders loads and stores of a work-item executing a kernel. This means that loads and stores preceding the <b>mem_fence</b> will be committed to memory before any loads and stores following the <b>mem_fence</b>.</p>
<p>The <i>flags</i> argument specifies the memory address space and can be set to a combination of the following literal values: <b>CLK_LOCAL_MEM_FENCE</b>, <b>CLK_GLOBAL_MEM_FENCE</b>.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-explicitmemoryfencefunctions/">explicitMemoryFenceFunctions</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 275, section 6.12.9 - Explicit Memory Fence Functions</p>
