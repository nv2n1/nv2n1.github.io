---
title: "probe::scheduler.wakeup(3)"
name: "probe-scheduler-wakeup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-wakeup/"
description: "probe::scheduler.wakeup – Task is woken up"
---

<p>probe::scheduler.wakeup – Task is woken up</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.wakeup </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>task_cpu</i></p>
<p>cpu of the task being woken up</p>
<p><i>task_state</i></p>
<p>state of the task being woken up</p>
<p><i>task_tid</i></p>
<p>tid of the task being woken up</p>
<p><i>task_pid</i></p>
<p>PID of the task being woken up</p>
<p><i>task_priority</i></p>
<p>priority of the task being woken up</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
