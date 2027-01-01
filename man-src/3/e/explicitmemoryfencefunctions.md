---
title: "explicitMemoryFenceFunctions(3)"
name: "explicitmemoryfencefunctions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explicitmemoryfencefunctions/"
description: "Explicit_Memory_Fence_Functions – Click an item in the table below for details about that function."
---

<p>Explicit_Memory_Fence_Functions – Click an item in the table below for details about that function.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>mem_fence</b>(3clc)</td> <td>Orders loads and stores of a work-item executing a kernel</td> </tr> <tr> <td><b>read_mem_fence</b>(3clc)</td> <td>Read memory barrier that orders only loads</td> </tr> <tr> <td><b>write_mem_fence</b>(3clc)</td> <td>Write memory barrier that orders only stores</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>These functions provide ordering between memory operations of a work-item.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-barrier/">barrier</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 275, section 6.12.9 - Explicit Memory Fence Functions</p>
