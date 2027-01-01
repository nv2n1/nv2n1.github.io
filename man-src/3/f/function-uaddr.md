---
title: "function::uaddr(3)"
name: "function-uaddr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-uaddr/"
description: "function::uaddr – User space address of current running task"
---

<p>function::uaddr – User space address of current running task</p> <h2>SYNOPSIS</h2>
<pre><code>    uaddr:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Returns the address in userspace that the current task was at when the probe occurred. When the current running task isn't a user space thread, or the address cannot be found, zero is returned. Can be used to see where the current task is combined with <b>usymname</b> or <b>usymdata</b>. Often the task will be in the VDSO where it entered the kernel.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
