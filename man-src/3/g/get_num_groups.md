---
title: "get_num_groups(3)"
name: "get_num_groups"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_num_groups/"
description: "get_num_groups – Returns the number of work-groups that will execute a kernel."
---

<p>get_num_groups – Returns the number of work-groups that will execute a kernel.</p> <h2></h2>
<p><b>size_t get_num_groups(uint </b><i>dimindx</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Returns the number of work-groups that will execute a kernel for dimension identified by <i>dimindx</i>. Valid values of <i>dimindx</i> are 0 to <b>get_work_dim</b>(3clc)() - 1. For other values of <i>dimindx</i>, <b>get_num_groups</b>() returns 1.</p>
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
