---
title: "svstat(8)"
name: "svstat"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svstat/"
description: "svstat – prints the status of services monitored by supervise(8)."
---

<p>svstat – prints the status of services monitored by <b>supervise</b>(8).</p> <h2>SYNOPSIS</h2>
<pre><code>svstat services</code></pre><h2>DESCRIPTION</h2>
<p><i>services</i> consists of any number of arguments, each argument naming a directory. <b>svstat</b> prints one human-readable line for each directory, saying whether <b>supervise</b>(8) is successfully running in that directory, and reporting the status information maintained by <b>supervise</b>(8).</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
