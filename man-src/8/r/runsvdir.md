---
title: "runsvdir(8)"
name: "runsvdir"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runsvdir/"
description: "runsvdir – starts and monitors a collection of runsv(8) processes"
---

<p>runsvdir – starts and monitors a collection of runsv(8) processes</p> <h2>SYNOPSIS</h2>
<pre><code>runsvdir [-P] dir [ log ]</code></pre><h2>DESCRIPTION</h2>
<p><i>dir</i> must be a directory. <i>log</i> is a space holder for a readproctitle log, and must be at least seven characters long or absent.</p>
<p><b>runsvdir</b> starts a <b>runsv</b>(8) process for each subdirectory, or symlink to a directory, in the services directory <i>dir</i>, up to a limit of 1000 subdirectories, and restarts a <b>runsv</b>(8) process if it terminates. <b>runsvdir</b> skips subdirectory names starting with dots. <b>runsv</b>(8) must be in <b>runsvdir</b>'s PATH.</p>
<p>At least every five seconds <b>runsvdir</b> checks whether the time of last modification, the inode, or the device, of the services directory <i>dir</i> has changed. If so, it re-scans the service directory, and if it sees a new subdirectory, or new symlink to a directory, in <i>dir</i>, it starts a new <b>runsv</b>(8) process; if <b>runsvdir</b> sees a subdirectory being removed that was previously there, it sends the corresponding <b>runsv</b>(8) process a TERM signal, stops monitoring this process, and so does not restart the <b>runsv</b>(8) process if it exits.</p>
<p>If the <i>log</i> argument is given to <b>runsvdir</b>, all output to standard error is redirected to this <i>log</i>, which is similar to the daemontools' <b>readproctitle</b> log. To see the most recent error messages, use a process-listing tool such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1). <b>runsvdir</b> writes a dot to the readproctitle log every 15 minutes so that old error messages expire.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b></dt> 
<dd>use <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2) to run each <b>runsv</b>(8) process in a new session and separate process group.</dd>
</dl> <h2>SIGNALS</h2>
<p>If <b>runsvdir</b> receives a TERM signal, it exits with 0 immediately.</p>
<p>If <b>runsvdir</b> receives a HUP signal, it sends a TERM signal to each <b>runsv</b>(8) process it is monitoring and then exits with 111.</p> <h2>SEE ALSO</h2>
<p>sv(8), runsv(8), runsvchdir(8), runit(8), runit-init(8), chpst(8), svlogd(8), utmpset(8), <a href="/docs/linux/man/2-setsid/">setsid</a>(2)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
