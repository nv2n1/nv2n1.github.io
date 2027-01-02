---
title: "rtapi_task_self(3)"
name: "rtapi_task_self"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_task_self/"
description: "rtapi_task_self – Retrieve ID of current task"
---

<p>rtapi_task_self – Retrieve ID of current task</p>
 <h2>SYNTAX</h2>
<p>void rtapi_task_self()</p>
 <h2>DESCRIPTION</h2>
<p><b>rtapi_task_self</b> retrieves the current task, or -EINVAL if not in a realtime task (e.g., in startup or shutdown code).</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from init/cleanup code, and from within realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>The task number previously returned by <b>rtapi_task_new</b> or -EINVAL.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_task_new(3rtapi)</b></p>
