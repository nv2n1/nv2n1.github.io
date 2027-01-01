---
title: "probe::signal.send_sig_queue(3)"
name: "probe-signal-send_sig_queue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-send_sig_queue/"
description: "probe::signal.send_sig_queue – Queuing a signal to a process"
---

<p>probe::signal.send_sig_queue – Queuing a signal to a process</p> <h2>SYNOPSIS</h2>
<pre><code>signal.send_sig_queue </code></pre><h2>VALUES</h2>
<p><i>sig</i></p>
<p>The queued signal</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>pid_name</i></p>
<p>Name of the process to which the signal is queued</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>sigqueue_addr</i></p>
<p>The address of the signal queue</p>
<p><i>sig_pid</i></p>
<p>The PID of the process to which the signal is queued</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
