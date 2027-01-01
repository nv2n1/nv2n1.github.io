---
title: "asyncCopyFunctions(3)"
name: "asynccopyfunctions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asynccopyfunctions/"
description: "Async_Copy_and_Prefetch_Functions – Asynchronous copies between global and local memory and a prefetch from global memory."
---

<p>Async_Copy_and_Prefetch_Functions – Asynchronous copies between global and local memory and a prefetch from global memory.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>async_work_group_copy</b>(3clc)</td> <td>Perform an async copy</td> </tr> <tr> <td><b>async_work_group_strided_copy</b>(3clc)</td> <td>Performs an async gather of <i>num_elements</i> <b>gentype</b> elements from source to destination.</td> </tr> <tr> <td><b>wait_group_events</b>(3clc)</td> <td>Wait for events that identify the <b>async_work_group_copy</b> operations to complete.</td> </tr> <tr> <td><b>prefetch</b>(3clc)</td> <td>Prefetch bytes into the global cache.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The OpenCL C programming language implements these functions that provide asynchronous copies between global and local memory and a prefetch from global memory.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 276, section 6.12.10 - Async Copies from Global to Local Memory...</p>
