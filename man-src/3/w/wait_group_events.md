---
title: "wait_group_events(3)"
name: "wait_group_events"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wait_group_events/"
description: "wait_group_events – Wait for events that identify the async_work_group_copy operations to complete."
---

<p>wait_group_events – Wait for events that identify the async_work_group_copy operations to complete.</p> <h2></h2>
<p><b>void wait_group_events(int </b><i>num_events</i><b>, event_t *</b><i>event_list</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Wait for events that identify the <b><a href="/docs/linux/man/3-async_work_group_copy/">async_work_group_copy</a></b>(3clc) operations to complete. The event objects specified in <i>event_list</i> will be released after the wait is performed.</p>
<p>This function must be encountered by all work-items in a work-group executing the kernel with the same <i>num_events</i> and event objects specified in <i>event_list</i>; otherwise the results are undefined.</p> <h2>NOTES</h2>
<p>The kernel must wait for the completion of all async copies using the <b>wait_group_events</b> built-in function before exiting; otherwise the behavior is undefined.</p> <h2>SPECIFICATION</h2>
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
