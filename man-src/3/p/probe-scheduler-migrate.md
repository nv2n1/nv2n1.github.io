---
title: "probe::scheduler.migrate(3)"
name: "probe-scheduler-migrate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-migrate/"
description: "probe::scheduler.migrate – Task migrating across cpus"
---

<p>probe::scheduler.migrate – Task migrating across cpus</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.migrate </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>task</i></p>
<p>the process that is being migrated</p>
<p><i>cpu_to</i></p>
<p>the destination cpu</p>
<p><i>pid</i></p>
<p>PID of the task being migrated</p>
<p><i>priority</i></p>
<p>priority of the task being migrated</p>
<p><i>cpu_from</i></p>
<p>the original cpu</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
