---
title: "supervise(8)"
name: "supervise"
section: "8"
letter: "s"
url: "/docs/linux/man/8-supervise/"
description: "supervise – starts and monitors a service."
---

<p>supervise – starts and monitors a service.</p> <h2>SYNOPSIS</h2>
<pre><code>supervise s</code></pre><h2>DESCRIPTION</h2>
<p><b>supervise</b> switches to the directory named <i>s</i> and starts ./run. It restarts ./run if ./run exits. It pauses for a second after starting ./run, so that it does not loop too quickly if ./run exits immediately.</p>
<p>If the file <i>s</i>/down exists, <b>supervise</b> does not start ./run immediately. You can use <b>svc</b>(8) to start ./run and to give other commands to <b>supervise</b>.</p>
<p><b>supervise</b> maintains status information in a binary format inside the directory <i>s</i>/supervise, which must be writable to <b>supervise</b>. The status information can be read by <b>svstat</b>(8).</p>
<p><b>supervise</b> may exit immediately after startup if it cannot find the files it needs in <i>s</i> or if another copy of <b>supervise</b> is already running in <i>s</i>. Once <b>supervise</b> is successfully running, it will not exit unless it is killed or specifically asked to exit. You can use <b>svok</b>(8) to check whether <b>supervise</b> is successfully running. You can use <b>svscan</b>(8) to reliably start a collection of <b>supervise</b> processes.</p> <h2>SEE ALSO</h2>
<p>svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
