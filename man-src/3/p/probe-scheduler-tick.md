---
title: "probe::scheduler.tick(3)"
name: "probe-scheduler-tick"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scheduler-tick/"
description: "probe::scheduler.tick – Schedulers internal tick, a processes timeslice accounting is updated"
---

<p>probe::scheduler.tick – Schedulers internal tick, a processes timeslice accounting is updated</p> <h2>SYNOPSIS</h2>
<pre><code>scheduler.tick </code></pre><h2>VALUES</h2>
<p><i>idle</i></p>
<p>boolean indicating whether current is the idle process</p>
<p><i>name</i></p>
<p>name of the probe point</p> <h2>CONTEXT</h2>
<p>The process whose accounting will be updated.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scheduler</i>(3stap)</p>
