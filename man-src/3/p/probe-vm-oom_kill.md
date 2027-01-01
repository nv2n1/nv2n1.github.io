---
title: "probe::vm.oom_kill(3)"
name: "probe-vm-oom_kill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-oom_kill/"
description: "probe::vm.oom_kill – Fires when a thread is selected for termination by the OOM killer"
---

<p>probe::vm.oom_kill – Fires when a thread is selected for termination by the OOM killer</p> <h2>SYNOPSIS</h2>
<pre><code>vm.oom_kill </code></pre><h2>VALUES</h2>
<p><i>task</i></p>
<p>the task being killed</p>
<p><i>name</i></p>
<p>name of the probe point</p> <h2>CONTEXT</h2>
<p>The process that tried to consume excessive memory, and thus triggered the OOM.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
