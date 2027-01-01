---
title: "function::task_current(3)"
name: "function-task_current"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_current/"
description: "function::task_current – The current task_struct of the current task"
---

<p>function::task_current – The current task_struct of the current task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_current:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the task_struct representing the current process. This address can be passed to the various task_*() functions to extract more task-specific data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
