---
title: "fixcrio(1)"
name: "fixcrio"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fixcrio/"
description: "fixcrio – inserts missing CRs at the ends of lines."
---

<p>fixcrio – inserts missing CRs at the ends of lines.</p> <h2>SYNOPSIS</h2>
<pre><code>fixcrio prog</code></pre><h2>DESCRIPTION</h2>
<p><b>fixcrio</b> runs <i>prog</i>. It inserts CR at the end of each line of input or output to <i>prog</i> that does not have a CR.</p>
<p><b>fixcrio</b> runs as a child process of <i>prog</i>. It exits when it sees the end of <i>prog</i>'s output.</p> <h2>SEE ALSO</h2>
<p>tcpserver(1), <a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), argv0(1), recordio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
