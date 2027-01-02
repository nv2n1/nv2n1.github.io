---
title: "svscanboot(8)"
name: "svscanboot"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svscanboot/"
description: "svscanboot – starts svscan(8) in the /service directory, with output and error messages logged through readproctitle(8)."
---

<p>svscanboot – starts <b>svscan</b>(8) in the /service directory, with output and error messages logged through <b>readproctitle</b>(8).</p>
<p>svscanboot is available in daemontools 0.75 and above.</p> <h2>SYNOPSIS</h2>
<pre><code>svscanboot</code></pre><h2>DESCRIPTION</h2>
<p><b>svscanboot</b> runs the pipeline</p>
<p>svscan /service 2&gt;&amp;1 | readproctitle service errors: .....</p>
<p>with 400 dots. The last 400 bytes of error messages from <b>svscan</b>(8) will be visible to <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) through <b>readproctitle</b>(8).</p>
<p><b>svscanboot</b> sets $PATH to</p>
<p> <br/> /command:/usr/local/bin:/usr/local/sbin: <br/> /bin:/sbin:/usr/bin:/usr/sbin:/usr/X11R6/bin</p>
<p>(all in one line, no space)</p>
<p>and clears all other environment variables. Program writers are encouraged to use globally allocated names in <b>/command</b>.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8), <a href="/docs/linux/man/1-ps/">ps</a>(1)</p>
<p> <br/> http://cr.yp.to/daemontools.html <br/> http://cr.yp.to/slashcommand.html</p>
