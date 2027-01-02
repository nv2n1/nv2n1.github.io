---
title: "rtapi_task_delete(3)"
name: "rtapi_task_delete"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_task_delete/"
description: "rtapi_task_new – create a realtime task"
---

<p>rtapi_task_new – create a realtime task</p>
 <h2>SYNTAX</h2>
<p>int rtapi_task_new(void (*<i>taskcode</i>)(void*), void *<i>arg</i>, 	int <i>prio</i>, unsigned long <i>stacksize</i>, int <i>uses_fp</i>)</p>
<p>int rtapi_task_delete(int <i>task_id</i>)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>taskcode</i></dt> 
<dd>A pointer to the function to be called when the task is started</dd> 
<dt><i>arg</i></dt> 
<dd>An argument to be passed to the <i>taskcode</i> function when the task is started</dd> 
<dt><i>prio</i></dt> 
<dd>A task priority value returned by <b>rtapi_prio_xxxx</b></dd> 
<dt><i>uses_fp</i></dt> 
<dd>A flag that tells the OS whether the task uses floating point or not.</dd> 
<dt><i>task_id</i></dt> 
<dd>A task ID returned by a previous call to <b>rtapi_task_new</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_task_new</b> creates but does not start a realtime task. The task is created in the &quot;paused&quot; state. To start it, call either <b>rtapi_task_start</b> for periodic tasks, or <b>rtapi_task_resume</b> for free-running tasks.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within init/cleanup code, not from realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>On success, returns a positive integer task ID. This ID is used for all subsequent calls that need to act on the task. On failure, returns an RTAPI status code.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_prio(3rtapi)</b>, <b>rtapi_task_start(3rtapi)</b>, <b>rtapi_task_wait(3rtapi)</b>, <b>rtapi_task_resume(3rtapi)</b></p>
