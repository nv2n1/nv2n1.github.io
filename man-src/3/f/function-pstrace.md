---
title: "function::pstrace(3)"
name: "function-pstrace"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-pstrace/"
description: "function::pstrace – Chain of processes and pids back to init(1)"
---

<p>function::pstrace – Chain of processes and pids back to <a href="/docs/linux/man/1-init/">init</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>    pstrace:string(task:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>Pointer to task struct of process</p> <h2>DESCRIPTION</h2>
<p>This function returns a string listing execname and pid for each process starting from <i>task</i> back to the process ancestor that <a href="/docs/linux/man/1-init/">init</a>(1) spawned.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::pstrace</i>(3stap)</p>
