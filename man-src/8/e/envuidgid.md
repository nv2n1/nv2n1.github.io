---
title: "envuidgid(8)"
name: "envuidgid"
section: "8"
letter: "e"
url: "/docs/linux/man/8-envuidgid/"
description: "envuidgid – runs another program with environment variables indicating a specified account's uid and gid."
---

<p>envuidgid – runs another program with environment variables indicating a specified account's uid and gid.</p> <h2>SYNOPSIS</h2>
<pre><code>envuidgid account child</code></pre><h2>DESCRIPTION</h2>
<p><i>account</i> is a single argument. <i>child</i> consists of one or more arguments.</p>
<p><b>envuidgid</b> sets $UID to <i>account</i>'s uid and $GID to <i>account</i>'s gid. It then runs <i>child</i>.</p> <h2>EXIT CODES</h2>
<p><b>envuidgid</b> exits 111 if it cannot find a UNIX account named <i>account</i>, if it runs out of memory for environment variables, or if it cannot run <i>child</i>. Otherwise its exit code is the same as that of <i>child</i>.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
