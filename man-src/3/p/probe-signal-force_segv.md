---
title: "probe::signal.force_segv(3)"
name: "probe-signal-force_segv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-force_segv/"
description: "probe::signal.force_segv – Forcing send of SIGSEGV"
---

<p>probe::signal.force_segv – Forcing send of SIGSEGV</p> <h2>SYNOPSIS</h2>
<pre><code>signal.force_segv </code></pre><h2>VALUES</h2>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>pid_name</i></p>
<p>Name of the process receiving the signal</p>
<p><i>sig</i></p>
<p>The number of the signal</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>sig_pid</i></p>
<p>The PID of the process receiving the signal</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
