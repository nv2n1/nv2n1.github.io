---
title: "probe::signal.wakeup(3)"
name: "probe-signal-wakeup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-wakeup/"
description: "probe::signal.wakeup – Sleeping process being wakened for signal"
---

<p>probe::signal.wakeup – Sleeping process being wakened for signal</p> <h2>SYNOPSIS</h2>
<pre><code>signal.wakeup </code></pre><h2>VALUES</h2>
<p><i>state_mask</i></p>
<p>A string representation indicating the mask of task states to wake. Possible values are TASK_INTERRUPTIBLE, TASK_STOPPED, TASK_TRACED, TASK_WAKEKILL, and TASK_INTERRUPTIBLE.</p>
<p><i>sig_pid</i></p>
<p>The PID of the process to wake</p>
<p><i>resume</i></p>
<p>Indicates whether to wake up a task in a STOPPED or TRACED state</p>
<p><i>pid_name</i></p>
<p>Name of the process to wake</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
