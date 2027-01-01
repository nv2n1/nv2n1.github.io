---
title: "probe::scheduler.wait_task(3)"
name: "probe-scheduler-wait_task"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-wait_task/"
description: "probe::scheduler.wait_task – Waiting on a task to unschedule (become inactive)"
---

<p>probe::scheduler.wait_task – Waiting on a task to unschedule (become inactive)</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.wait_task </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>task_pid</i></p>
<p>PID of the task the scheduler is waiting on</p>
<p><i>task_priority</i></p>
<p>priority of the task</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
