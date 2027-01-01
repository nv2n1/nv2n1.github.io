---
title: "function::task_ancestry(3)"
name: "function-task_ancestry"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_ancestry/"
description: "function::task_ancestry – The ancestry of the given task"
---

<p>function::task_ancestry – The ancestry of the given task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_ancestry:string(task:long,with_time:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer</p>
<p><i>with_time</i></p>
<p>set to 1 to also print the start time of processes (given as a delta from boot time)</p> <h2>DESCRIPTION</h2>
<p>Return the ancestry of the given task in the form of “grandparent_process=&gt;parent_process=&gt;process”.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_ancestry</i>(3stap)</p>
