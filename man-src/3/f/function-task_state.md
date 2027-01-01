---
title: "function::task_state(3)"
name: "function-task_state"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_state/"
description: "function::task_state – The state of the task"
---

<p>function::task_state – The state of the task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_state:long(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p> <h2>DESCRIPTION</h2>
<p>Return the state of the given task, one of: TASK_RUNNING (0), TASK_INTERRUPTIBLE (1), TASK_UNINTERRUPTIBLE (2), TASK_STOPPED (4), TASK_TRACED (8), EXIT_ZOMBIE (16), or EXIT_DEAD (32).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
