---
title: "function::task_ns_tid(3)"
name: "function-task_ns_tid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_ns_tid/"
description: "function::task_ns_tid – The thread identifier of the task as seen in a namespace"
---

<p>function::task_ns_tid – The thread identifier of the task as seen in a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    task_ns_tid:long(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p> <h2>DESCRIPTION</h2>
<p>This function returns the thread id of the given task as seen in the pid namespace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
