---
title: "probe::signal.checkperm(3)"
name: "probe-signal-checkperm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-checkperm/"
description: "probe::signal.checkperm – Check being performed on a sent signal"
---

<p>probe::signal.checkperm – Check being performed on a sent signal</p> <h2>SYNOPSIS</h2>
<pre><code>signal.checkperm </code></pre><h2>VALUES</h2>
<p><i>pid_name</i></p>
<p>Name of the process receiving the signal</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>si_code</i></p>
<p>Indicates the signal type</p>
<p><i>task</i></p>
<p>A task handle to the signal recipient</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>sinfo</i></p>
<p>The address of the siginfo structure</p>
<p><i>sig</i></p>
<p>The number of the signal</p>
<p><i>sig_pid</i></p>
<p>The PID of the process receiving the signal</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
