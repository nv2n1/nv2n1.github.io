---
title: "function::task_parent(3)"
name: "function-task_parent"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_parent/"
description: "function::task_parent – The task_struct of the parent task"
---

<p>function::task_parent – The task_struct of the parent task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_parent:long(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p> <h2>DESCRIPTION</h2>
<p>This function returns the parent task_struct of the given task. This address can be passed to the various task_*() functions to extract more task-specific data.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
