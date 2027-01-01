---
title: "function::task_start_time(3)"
name: "function-task_start_time"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_start_time/"
description: "function::task_start_time – Start time of the given task"
---

<p>function::task_start_time – Start time of the given task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_start_time:long(tid:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>tid</i></p>
<p>Thread id of the given task</p> <h2>DESCRIPTION</h2>
<p>Returns the start time of the given task in nanoseconds since boot time or 0 if the task does not exist.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
