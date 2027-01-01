---
title: "probe::signal.flush(3)"
name: "probe-signal-flush"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-flush/"
description: "probe::signal.flush – Flushing all pending signals for a task"
---

<p>probe::signal.flush – Flushing all pending signals for a task</p> <h2>SYNOPSIS</h2>
<pre><code>signal.flush </code></pre><h2>VALUES</h2>
<p><i>task</i></p>
<p>The task handler of the process performing the flush</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>pid_name</i></p>
<p>The name of the process associated with the task performing the flush</p>
<p><i>sig_pid</i></p>
<p>The PID of the process associated with the task performing the flush</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
