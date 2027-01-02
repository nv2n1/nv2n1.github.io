---
title: "svok(8)"
name: "svok"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svok/"
description: "svok – checks whether supervise(8) is running."
---

<p>svok – checks whether <b>supervise(8)</b> is running.</p> <h2>SYNOPSIS</h2>
<pre><code>svok service</code></pre><h2>DESCRIPTION</h2>
<p><b>svok</b> checks whether <b>supervise</b>(8) is successfully running in the directory named <i>service</i>.</p> <h2>EXIT CODES</h2>
<p>It silently exits 0 if <b>supervise</b>(8) is successfully running. It silently exits 100 if <b>supervise</b>(8) is not successfully running.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
