---
title: "probe::scheduler.ctxswitch(3)"
name: "probe-scheduler-ctxswitch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-ctxswitch/"
description: "probe::scheduler.ctxswitch – A context switch is occuring."
---

<p>probe::scheduler.ctxswitch – A context switch is occuring.</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.ctxswitch </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>next_tid</i></p>
<p>The TID of the process to be switched in</p>
<p><i>nexttsk_state</i></p>
<p>the state of the process to be switched in</p>
<p><i>next_pid</i></p>
<p>The PID of the process to be switched in</p>
<p><i>next_priority</i></p>
<p>The priority of the process to be switched in</p>
<p><i>prev_task_name</i></p>
<p>The name of the process to be switched out</p>
<p><i>next_task_name</i></p>
<p>The name of the process to be switched in</p>
<p><i>prev_priority</i></p>
<p>The priority of the process to be switched out</p>
<p><i>prev_pid</i></p>
<p>The PID of the process to be switched out</p>
<p><i>prevtsk_state</i></p>
<p>the state of the process to be switched out</p>
<p><i>prev_tid</i></p>
<p>The TID of the process to be switched out</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
