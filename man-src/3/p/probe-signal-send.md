---
title: "probe::signal.send(3)"
name: "probe-signal-send"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-send/"
description: "probe::signal.send – Signal being sent to a process"
---

<p>probe::signal.send – Signal being sent to a process</p> <h2>SYNOPSIS</h2>
<pre><code>signal.send </code></pre><h2>VALUES</h2>
<p><i>sig</i></p>
<p>The number of the signal</p>
<p><i>sinfo</i></p>
<p>The address of siginfo struct</p>
<p><i>name</i></p>
<p>The name of the function used to send out the signal</p>
<p><i>task</i></p>
<p>A task handle to the signal recipient</p>
<p><i>si_code</i></p>
<p>Indicates the signal type</p>
<p><i>pid_name</i></p>
<p>The name of the signal recipient</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>send2queue</i></p>
<p>Indicates whether the signal is sent to an existing sigqueue (deprecated in SystemTap 2.1)</p>
<p><i>shared</i></p>
<p>Indicates whether the signal is shared by the thread group</p>
<p><i>sig_pid</i></p>
<p>The PID of the process receiving the signal</p> <h2>CONTEXT</h2>
<p>The signal's sender.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
