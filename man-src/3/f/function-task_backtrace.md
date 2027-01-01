---
title: "function::task_backtrace(3)"
name: "function-task_backtrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_backtrace/"
description: "function::task_backtrace – Hex backtrace of an arbitrary task"
---

<p>function::task_backtrace – Hex backtrace of an arbitrary task</p> <h2>SYNOPSIS</h2>
<pre><code>    task_backtrace:string(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>pointer to task_struct</p> <h2>DESCRIPTION</h2>
<p>This function returns a string of hex addresses that are a backtrace of the stack of a particular task Output may be truncated as per maximum string length. Deprecated in SystemTap 1.6.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-unwind</i>(3stap)</p>
