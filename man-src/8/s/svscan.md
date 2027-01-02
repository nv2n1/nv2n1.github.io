---
title: "svscan(8)"
name: "svscan"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svscan/"
description: "svscan – starts and monitors a collection of services"
---

<p>svscan – starts and monitors a collection of services</p> <h2>SYNOPSIS</h2>
<pre><code>svscan [ directory ]</code></pre><h2>DESCRIPTION</h2>
<p><b>svscan</b> starts one <b>supervise</b>(8) process for each subdirectory of the current directory, up to a limit of 1000 subdirectories. <b>svscan</b> skips subdirectory names starting with dots. <b>supervise</b>(8) must be in <b>svscan</b>'s path.</p>
<p><b>svscan</b> optionally starts a pair of <b>supervise</b>(8) processes, one for a subdirectory <i>s</i>, one for <i>s/<b>log</b></i><b>,</b> <b>with a pipe between them. It does this if the name</b> <i>s</i> is at most 255 bytes long and <i>s/<b>log</b></i> <b>exists. (In versions 0.70 and below, it does this if</b> <i>s</i> is sticky.) <b>svscan</b> needs two free descriptors for each pipe.</p>
<p>Every five seconds, <b>svscan</b> checks for subdirectories again. If it sees a new subdirectory, it starts a new <b>supervise</b>(8) process. If it sees an old subdirectory where a <b>supervise</b>(8) process has exited, it restarts the <b>supervise</b>(8) process. In the <b>log</b> case it reuses the same pipe so that no data is lost.</p>
<p><b>svscan</b> is designed to run forever. If it has trouble creating a pipe or running <b>supervise</b>(8), it prints a message to stderr; it will try again five seconds later.</p>
<p>If <b>svscan</b> is given a command-line argument <i>directory</i>, it switches to that <i>directory</i> when it starts.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
