---
title: "get_local_size(3)"
name: "get_local_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_local_size/"
description: "get_local_size – Returns the number of local work-items."
---

<p>get_local_size – Returns the number of local work-items.</p> <h2></h2>
<p><b>size_t get_local_size(uint </b><i>dimindx</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Returns the number of local work-items specified in dimension identified by <i>dimindx</i>. This value is given by the <i>local_work_size</i> argument to <b><a href="/docs/linux/man/3-clenqueuendrangekernel/">clEnqueueNDRangeKernel</a></b>(3clc) if <i>local_work_size</i> is not NULL; otherwise the OpenCL implementation chooses an appropriate <i>local_work_size</i> value which is returned by this function. Valid values of <i>dimindx</i> are 0 to <b>get_work_dim</b>(3clc)() - 1. For other values of <i>dimindx</i>, <b>get_local_size</b>() returns 1.</p>
<p>For <b><a href="/docs/linux/man/3-clenqueuetask/">clEnqueueTask</a></b>(3clc), this always returns 1.</p> <h2>SPECIFICATION</h2>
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
