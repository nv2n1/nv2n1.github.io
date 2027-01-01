---
title: "probe::scheduler.wakeup_new(3)"
name: "probe-scheduler-wakeup_new"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-wakeup_new/"
description: "probe::scheduler.wakeup_new – Newly created task is woken up for the first time"
---

<p>probe::scheduler.wakeup_new – Newly created task is woken up for the first time</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.wakeup_new </code></pre><h2>VALUES</h2>
<p><i>task_pid</i></p>
<p>PID of the new task woken up</p>
<p><i>task_priority</i></p>
<p>priority of the new task</p>
<p><i>task_cpu</i></p>
<p>cpu of the task woken up</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>task_tid</i></p>
<p>TID of the new task woken up</p>
<p><i>task_state</i></p>
<p>state of the task woken up</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
