---
title: "function::task_time_string_tid(3)"
name: "function-task_time_string_tid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_time_string_tid/"
description: "function::task_time_string_tid – Human readable string of task time usage"
---

<p>function::task_time_string_tid – Human readable string of task time usage</p> <h2>SYNOPSIS</h2>
<pre><code>    task_time_string_tid:string(tid:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>tid</i></p>
<p>Thread id of the given task</p> <h2>DESCRIPTION</h2>
<p>Returns a human readable string showing the user and system time the given task has used up to now. For example “usr: 0m12.908s, sys: 1m6.851s”.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
