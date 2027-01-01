---
title: "function::task_ns_gid(3)"
name: "function-task_ns_gid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_ns_gid/"
description: "function::task_ns_gid – The group identifier of the task as seen in a namespace"
---

<p>function::task_ns_gid – The group identifier of the task as seen in a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>    task_ns_gid:long(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p> <h2>DESCRIPTION</h2>
<p>This function returns the group id of the given task as seen in in the given user namespace.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task</i>(3stap)</p>
