---
title: "workItemFunctions(3)"
name: "workitemfunctions"
section: "3"
letter: "w"
url: "/docs/linux/man/3-workitemfunctions/"
description: "Work-Item_Built-In_Functions – Click an item in the table below for details about that function."
---

<p>Work-Item_Built-In_Functions – Click an item in the table below for details about that function.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>get_work_dim</b>(3clc)</td> <td>Number of dimensions in use</td> </tr> <tr> <td><b>get_global_size</b>(3clc)</td> <td>Number of global work items</td> </tr> <tr> <td><b>get_global_id</b>(3clc)</td> <td>Global work item ID value</td> </tr> <tr> <td><b>get_local_size</b>(3clc)</td> <td>Number of local work items</td> </tr> <tr> <td><b>get_local_id</b>(3clc)</td> <td>Local work item ID</td> </tr> <tr> <td><b>get_num_groups</b>(3clc)</td> <td>Number of work groups</td> </tr> <tr> <td><b>get_group_id</b>(3clc)</td> <td>Work group ID</td> </tr> <tr> <td><b>get_global_offset</b>(3clc)</td> <td>Work offset</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>Built-in work-item functions can be used to query the number of dimensions, the global and local work size specified to <b><a href="/docs/linux/man/3-clenqueuendrangekernel/">clEnqueueNDRangeKernel</a></b>(3clc), and the global and local identifier of each work-item when this kernel is being executed on a device. The number of dimensions, the global and local work size when executing a kernel using the function <b><a href="/docs/linux/man/3-clenqueuetask/">clEnqueueTask</a></b>(3clc) is one.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-clenqueuendrangekernel/">clEnqueueNDRangeKernel</a></b>(3clc), <b><a href="/docs/linux/man/3-clenqueuetask/">clEnqueueTask</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 242, section 6.12.1 - Work-Item Functions</p>
