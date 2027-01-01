---
title: "function::task_stime(3)"
name: "function-task_stime"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_stime/"
description: "function::task_stime – System time of the task"
---

<p>function::task_stime – System time of the task</p> <h2>SYNOPSIS</h2>
<pre><code>1) task_stime:long()
2) task_stime:long(tid:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>tid</i></p>
<p>Thread id of the given task</p> <h2>DESCRIPTION</h2>
<p>1) Returns the system time of the current task in cputime. Does not include any time used by other tasks in this process, nor does it include any time of the children of this task.</p>
<p>2) Returns the system time of the given task in cputime, or zero if the task doesn't exist. Does not include any time used by other tasks in this process, nor does it include any time of the children of this task.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
