---
title: "probe::signal.syskill(3)"
name: "probe-signal-syskill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-syskill/"
description: "probe::signal.syskill – Sending kill signal to a process"
---

<p>probe::signal.syskill – Sending kill signal to a process</p> <h2>SYNOPSIS</h2>
<pre><code>signal.syskill </code></pre><h2>VALUES</h2>
<p><i>sig_pid</i></p>
<p>The PID of the process receiving the signal</p>
<p><i>sig</i></p>
<p>The specific signal sent to the process</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>task</i></p>
<p>A task handle to the signal recipient</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>pid_name</i></p>
<p>The name of the signal recipient</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
