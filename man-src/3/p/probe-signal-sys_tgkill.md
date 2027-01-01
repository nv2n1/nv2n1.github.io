---
title: "probe::signal.sys_tgkill(3)"
name: "probe-signal-sys_tgkill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-sys_tgkill/"
description: "probe::signal.sys_tgkill – Sending kill signal to a thread group"
---

<p>probe::signal.sys_tgkill – Sending kill signal to a thread group</p> <h2>SYNOPSIS</h2>
<pre><code>signal.sys_tgkill </code></pre><h2>VALUES</h2>
<p><i>sig_pid</i></p>
<p>The PID of the thread receiving the kill signal</p>
<p><i>task</i></p>
<p>A task handle to the signal recipient</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>sig</i></p>
<p>The specific kill signal sent to the process</p>
<p><i>tgid</i></p>
<p>The thread group ID of the thread receiving the kill signal</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>pid_name</i></p>
<p>The name of the signal recipient</p> <h2>DESCRIPTION</h2>
<p>The tgkill call is similar to tkill, except that it also allows the caller to specify the thread group ID of the thread to be signalled. This protects against TID reuse.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
