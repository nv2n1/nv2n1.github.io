---
title: "ttyautolock(1)"
name: "ttyautolock"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttyautolock/"
description: "ttyautolock – Lock session if associated TTY loses focus"
---

<p><b>ttyautolock</b> - Lock session if associated TTY loses focus</p> <h2>SYNOPSIS</h2>
<pre><code>[SESSION_ID | auto]</code></pre><h2>DESCRIPTION</h2>
<p>Takes <i>session ID</i> or <b>auto</b>, finds associated TTY, watches <b>/sys/class/tty/tty0/active</b> for changes. Locks session on transition from associated TTY to any other. Locking is done via &quot;<b>loginctl lock-session</b>&quot;.</p>
<p><b>auto</b> argument relies on &quot;<b>loginctl show-session auto</b>&quot; behavior.</p> <h2>SYSTEMD USER SERVICE</h2>
<p><b>ttyautolock@.service</b> with default <b>auto</b> specifier can be enabled and started to always lock graphical session on TTY switch.</p>
<p>Alternatively it can be started on-demand and with custom session ID as specifier.</p> <h2>SEE ALSO</h2>
<p><b>loginct</b>(1), <b><a href="/docs/linux/man/1-inotifywait/">inotifywait</a></b>(1)</p>
