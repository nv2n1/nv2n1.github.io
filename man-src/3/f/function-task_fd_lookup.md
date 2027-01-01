---
title: "function::task_fd_lookup(3)"
name: "function-task_fd_lookup"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_fd_lookup/"
description: "function::task_fd_lookup – get the file struct for a task's fd"
---

<p>function::task_fd_lookup – get the file struct for a task's fd</p> <h2>SYNOPSIS</h2>
<pre><code>    task_fd_lookup:long(task:long,fd:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer.</p>
<p><i>fd</i></p>
<p>file descriptor number.</p> <h2>DESCRIPTION</h2>
<p>Returns the file struct pointer for a task's file descriptor.</p>
