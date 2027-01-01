---
title: "function::is_sig_blocked(3)"
name: "function-is_sig_blocked"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-is_sig_blocked/"
description: "function::is_sig_blocked – Returns 1 if the signal is currently blocked, or 0 if it is not"
---

<p>function::is_sig_blocked – Returns 1 if the signal is currently blocked, or 0 if it is not</p> <h2>SYNOPSIS</h2>
<pre><code>    is_sig_blocked:long(task:long,sig:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>address of the task_struct to query.</p>
<p><i>sig</i></p>
<p>the signal number to test.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
