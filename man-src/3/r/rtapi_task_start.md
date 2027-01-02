---
title: "rtapi_task_start(3)"
name: "rtapi_task_start"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_task_start/"
description: "rtapi_task_start – start a realtime task in periodic mode"
---

<p>rtapi_task_start – start a realtime task in periodic mode</p>
 <h2>SYNTAX</h2>
<p>int rtapi_task_start(int <i>task_id</i>, unsigned long <i>period_nsec</i>)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>task_id</i></dt> 
<dd>A task ID returned by a previous call to <b>rtapi_task_new</b></dd> 
<dt><i>period_nsec</i></dt> 
<dd>The clock period in nanoseconds between iterations of a periodic task</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_task_start</b> starts a task in periodic mode. The task must be in the <i>paused</i> state.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within init/cleanup code, not from realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>Returns an RTAPI status code.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_task_new(3rtapi)</b>, <b>rtapi_task_pause(3rtapi)</b>, <b>rtapi_task_resume(3rtapi)</b></p>
