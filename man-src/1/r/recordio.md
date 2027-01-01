---
title: "recordio(1)"
name: "recordio"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recordio/"
description: "recordio – records the input and output of a program."
---

<p>recordio – records the input and output of a program.</p> <h2>SYNOPSIS</h2>
<pre><code>recordio prog</code></pre><h2>DESCRIPTION</h2>
<p><b>recordio</b> runs <i>prog</i>. It prints lines to descriptor 2 showing the input and output of <i>prog</i>.</p>
<p>At the beginning of each line on descriptor 2, <b>recordio</b> inserts the <i>prog</i> process ID, along with &lt; for input or &gt; for output. At the end of each line it inserts +, a space, or [EOF]; a space indicates that there was a new line in the input or output, and [EOF] indicates the end of input or output.</p>
<p><b>recordio</b> prints every packet of input and output immediately. It does not attempt to combine packets into coherent lines. For example,</p>
<dl> 
 
<dd>recordio sh -c 'cat /dev/fd/8 2&gt;&amp;1' &gt; /dev/null</dd>
</dl>
<p>could produce</p>
<p> <br/> 5135 &gt; cat: /dev/fd/8: Bad file descriptor <br/> 5135 &gt; [EOF]</p>
<p>or</p>
<p> <br/> 5135 &gt; cat: + <br/> 5135 &gt; /dev/fd/8+ <br/> 5135 &gt; : + <br/> 5135 &gt; Bad file descriptor <br/> 5135 &gt; [EOF]</p>
<p>if the cat program prints several packets.</p>
<p><b>recordio</b> uses several lines for long packets to guarantee that each line is printed atomically.</p>
<p><b>recordio</b> runs as a child process of <i>prog</i>. It exits when it sees the end of <i>prog</i>'s output.</p> <h2>SEE ALSO</h2>
<p>tcpserver(1), <a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), argv0(1), fixcrio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
