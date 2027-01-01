---
title: "probe::kprocess.create(3)"
name: "probe-kprocess-create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-kprocess-create/"
description: "probe::kprocess.create – Fires whenever a new process or thread is successfully created"
---

<p>probe::kprocess.create – Fires whenever a new process or thread is successfully created</p> <h2>SYNOPSIS</h2>
<pre><code>kprocess.create </code></pre><h2>VALUES</h2>
<p><i>new_tid</i></p>
<p>The TID of the newly created task</p>
<p><i>new_pid</i></p>
<p>The PID of the newly created process</p> <h2>CONTEXT</h2>
<p>Parent of the created process.</p> <h2>DESCRIPTION</h2>
<p>Fires whenever a new process is successfully created, either as a result of fork (or one of its syscall variants), or a new kernel thread.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::kprocess</i>(3stap)</p>
