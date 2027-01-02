---
title: "fghack(8)"
name: "fghack"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fghack/"
description: "fghack – is an anti-backgrounding tool."
---

<p>fghack – is an anti-backgrounding tool.</p> <h2>SYNOPSIS</h2>
<pre><code>fghack child</code></pre><h2>DESCRIPTION</h2>
<p><b>fghack</b> runs <i>child</i> with many extra descriptors writing to a pipe. <b>fghack</b> reads and discards any data written to the pipe. After <i>child</i> has exited and the pipe has been closed, <b>fghack</b> exits.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
