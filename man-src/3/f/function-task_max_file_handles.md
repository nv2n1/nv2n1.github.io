---
title: "function::task_max_file_handles(3)"
name: "function-task_max_file_handles"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_max_file_handles/"
description: "function::task_max_file_handles – The max number of open files for the task"
---

<p>function::task_max_file_handles – The max number of open files for the task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_max_file_handles:long(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p> <h2>DESCRIPTION</h2>
<p>This function returns the maximum number of file handlers for the given task.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
