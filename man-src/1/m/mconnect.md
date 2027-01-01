---
title: "mconnect(1)"
name: "mconnect"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mconnect/"
description: "mconnect – connects to a remote SMTP server."
---

<p>mconnect – connects to a remote SMTP server.</p> <h2>SYNOPSIS</h2>
<pre><code>mconnect [ host [ port ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mconnect</b> connects to <i>port</i> on <i>host</i>. It sends its input to <i>host</i>, adding a CR to each line. Meanwhile it prints anything it receives from <i>host</i>.</p>
<p>If <i>port</i> is not supplied, mconnect uses port 25 (SMTP).</p>
<p>If <i>host</i> is not supplied, mconnect connects to the local host.</p> <h2>SEE ALSO</h2>
<p>tcpserver(1), <a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), argv0(1), fixcrio(1), recordio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
