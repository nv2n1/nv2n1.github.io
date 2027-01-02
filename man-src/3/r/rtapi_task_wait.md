---
title: "rtapi_task_wait(3)"
name: "rtapi_task_wait"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_task_wait/"
description: "rtapi_task_wait – suspend execution of this periodic task"
---

<p>rtapi_task_wait – suspend execution of this periodic task</p>
 <h2>SYNTAX</h2>
<p>void rtapi_task_wait()</p>
 <h2>DESCRIPTION</h2>
<p><b>rtapi_task_wait</b> suspends execution of the current task until the next period. The task must be periodic. If not, the result is undefined.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within a periodic realtime task.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_task_start(3rtapi)</b>, <b>rtapi_task_pause(3rtapi)</b></p>
