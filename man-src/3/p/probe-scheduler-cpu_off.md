---
title: "probe::scheduler.cpu_off(3)"
name: "probe-scheduler-cpu_off"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-cpu_off/"
description: "probe::scheduler.cpu_off – Process is about to stop running on a cpu"
---

<p>probe::scheduler.cpu_off – Process is about to stop running on a cpu</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.cpu_off </code></pre><h2>VALUES</h2>
<p><i>task_next</i></p>
<p>the process replacing current</p>
<p><i>idle</i></p>
<p>boolean indicating whether current is the idle process</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>task_prev</i></p>
<p>the process leaving the cpu (same as current)</p> <h2>CONTEXT</h2>
<p>The process leaving the cpu.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
