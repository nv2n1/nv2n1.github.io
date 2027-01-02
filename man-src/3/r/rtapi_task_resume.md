---
title: "rtapi_task_resume(3)"
name: "rtapi_task_resume"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_task_resume/"
description: "rtapi_task_pause, rtapi_task_resume – pause and resume real-time tasks"
---

<p>rtapi_task_pause, rtapi_task_resume – pause and resume real-time tasks</p>
 <h2>SYNTAX</h2>
<p>void rtapi_task_pause(int <i>task_id</i>)</p>
<p>void rtapi_task_resume(int <i>task_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>task_id</i></dt> 
<dd>An RTAPI task identifier returned by an earlier call to <b>rtapi_task_new</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_task_resume</b> starts a task in free-running mode. The task must be in the &quot;paused&quot; state.</p>
<p>A free running task runs continuously until either:</p>
<dl> 
<dt>1)</dt> 
<dd>It is prempted by a higher priority task. It will resume as soon as the higher priority task releases the CPU.</dd> 
<dt>2)</dt> 
<dd>It calls a blocking function, like <b>rtapi_sem_take</b>. It will resume when the function unblocks.</dd> 
<dt>3)</dt> 
<dd>It is returned to the &quot;paused&quot; state by <b>rtapi_task_pause</b>. May be called from init/cleanup code, and from within realtime tasks.   <p><b>rtapi_task_pause</b> causes a task to stop execution and change to the &quot;paused&quot; state. The task can be free-running or periodic. Note that <b>rtapi_task_pause</b> may called from any task, or from init or cleanup code, not just from the task that is to be paused. The task will resume execution when either <b>rtapi_task_resume</b> or <b>rtapi_task_start</b> (depending on whether this is a free-running or periodic task) is called.</p>   </dd>
</dl> <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from init/cleanup code, and from within realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>An RTAPI status code.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_task_new(3rtapi)</b>, <b>rtapi_task_start(3rtapi)</b></p>
