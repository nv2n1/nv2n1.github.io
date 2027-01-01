---
title: "function::task_ns_pid(3)"
name: "function-task_ns_pid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_ns_pid/"
description: "function::task_ns_pid – The process identifier of the task"
---

<p>function::task_ns_pid – The process identifier of the task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_ns_pid:long(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p> <h2>DESCRIPTION</h2>
<p>This fucntion returns the process id of the given task based on the specified pid namespace..</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
