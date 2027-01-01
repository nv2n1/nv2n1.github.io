---
title: "probe::scheduler.cpu_on(3)"
name: "probe-scheduler-cpu_on"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-cpu_on/"
description: "probe::scheduler.cpu_on – Process is beginning execution on a cpu"
---

<p>probe::scheduler.cpu_on – Process is beginning execution on a cpu</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.cpu_on </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>idle</i></p>
<p>- boolean indicating whether current is the idle process</p>
<p><i>task_prev</i></p>
<p>the process that was previously running on this cpu</p> <h2>CONTEXT</h2>
<p>The resuming process.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
