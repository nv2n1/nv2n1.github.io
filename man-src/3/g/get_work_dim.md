---
title: "get_work_dim(3)"
name: "get_work_dim"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_work_dim/"
description: "get_work_dim – Returns the number of dimensions in use."
---

<p>get_work_dim – Returns the number of dimensions in use.</p> <h3></h3>
<table> <tr> <td><b>scalarDataTypes</b>(3clc) <b>get_work_dim</b> ()</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>This is the value given to the <i>work_dim</i> argument specified in <b><a href="/docs/linux/man/3-clenqueuendrangekernel/">clEnqueueNDRangeKernel</a></b>(3clc).</p>
<p>For <b><a href="/docs/linux/man/3-clenqueuetask/">clEnqueueTask</a></b>(3clc), this returns one.</p> <h2>SPECIFICATION</h2>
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
