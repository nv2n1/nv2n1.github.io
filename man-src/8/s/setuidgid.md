---
title: "setuidgid(8)"
name: "setuidgid"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setuidgid/"
description: "setuidgid – runs another program under a specified account's uid and gid."
---

<p>setuidgid – runs another program under a specified account's uid and gid.</p> <h2>SYNOPSIS</h2>
<pre><code>setuidgid account child</code></pre><h2>DESCRIPTION</h2>
<p><i>account</i> is a single argument. <i>child</i> consists of one or more arguments.</p>
<p><b>setuidgid</b> sets its uid and gid to <i>account</i>'s uid and gid, removing all supplementary groups. It then runs <i>child</i>.</p>
<p><b>setuidgid</b> cannot be run by anyone other than root.</p> <h2>EXIT CODES</h2>
<p><b>setuidgid</b> exits 111 if it cannot find a UNIX account named <i>account</i><b>,</b> if it cannot setgid, if it cannot setuid, or if it cannot run <i>child</i>. Otherwise its exit code is the same as that of <i>child</i>.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
