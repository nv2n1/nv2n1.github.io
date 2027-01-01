---
title: "get_global_offset(3)"
name: "get_global_offset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_global_offset/"
description: "get_global_offset – Returns the offset values specified in global_work_offset argument to clEnqueueNDRangeKernel."
---

<p>get_global_offset – Returns the offset values specified in global_work_offset argument to clEnqueueNDRangeKernel.</p> <h2></h2>
<p><b>size_t get_global_offset(uint </b><i>dimindx</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Returns the offset values specified in <i>global_work_offset</i> argument to <b><a href="/docs/linux/man/3-clenqueuendrangekernel/">clEnqueueNDRangeKernel</a></b>(3clc). Valid values of <i>dimindx</i> are 0 to <b>get_work_dim</b>(3clc)() - 1. For other values, <b>get_global_offset</b>() returns 0.</p>
<p>For <b><a href="/docs/linux/man/3-clenqueuetask/">clEnqueueTask</a></b>(3clc), this returns 0.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>workItemFunctions</b>(3clc), <b><a href="/docs/linux/man/3-clenqueuendrangekernel/">clEnqueueNDRangeKernel</a></b>(3clc), <b><a href="/docs/linux/man/3-clenqueuetask/">clEnqueueTask</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 242, section 6.12.1 - Work-Item Functions</p>
