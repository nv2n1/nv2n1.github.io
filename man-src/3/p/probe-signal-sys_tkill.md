---
title: "probe::signal.sys_tkill(3)"
name: "probe-signal-sys_tkill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-sys_tkill/"
description: "probe::signal.sys_tkill – Sending a kill signal to a thread"
---

<p>probe::signal.sys_tkill – Sending a kill signal to a thread</p> <h2>SYNOPSIS</h2>
<pre><code>signal.sys_tkill </code></pre><h2>VALUES</h2>
<p><i>sig_pid</i></p>
<p>The PID of the process receiving the kill signal</p>
<p><i>task</i></p>
<p>A task handle to the signal recipient</p>
<p><i>sig</i></p>
<p>The specific signal sent to the process</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>pid_name</i></p>
<p>The name of the signal recipient</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p> <h2>DESCRIPTION</h2>
<p>The tkill call is analogous to <a href="/docs/linux/man/2-kill/">kill</a>(2), except that it also allows a process within a specific thread group to be targeted. Such processes are targeted through their unique thread IDs (TID).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
