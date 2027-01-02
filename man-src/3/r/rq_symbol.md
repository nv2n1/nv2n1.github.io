---
title: "rq_symbol(3)"
name: "rq_symbol"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rq_symbol/"
description: "rq_symbol – generate RaptorQ encoding symbol"
---

<p>rq_symbol – generate RaptorQ encoding symbol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lcrq.h&gt;
int rq_symbol(rq_t *rq, rq_pid_t *pid, uint8_t *sym, int flags);</code></pre><p>Compile and link with -llcrq.</p><h2>DESCRIPTION</h2>
<p>Generates a RaptorQ encoding symbol ready for sending.</p>
<p>Before calling <b>rq_symbol()</b> the intermediate symbols must first be created with a call to <b>rq_encode</b>(3).</p>
<p><i>rq</i> must be a pointer to valid <b>rq_t</b> context</p>
<p><i>pid</i> will be set to the FEC payload ID as per Section 3.2 of RFC6330:</p>

<pre>0                   1                   2                   3
0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|     SBN       |               Encoding Symbol ID              |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
</pre>
<p>SBN (Source Block Number) is an 8 bit unsigned integer. The Encoding Symbol ID (ESI) is a 24 bit unsigned integer in network byte order.</p>
<p>On success, <i>sym</i> will be a pointer to the encoding symbol.</p>
<p><i>flags</i> can be set to:</p>
<dl> 
<dt><b>RQ_RAND</b></dt> 
<dd>Generate a random repair symbol instead of returning the next ESI.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the encoded symbol.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>rq_init</b>(3), <b>rq_free</b>(3), <b>rq_encode</b>(3), <b>rq_decode</b>(3), <b>rq_query</b>(3), <b>lcrq</b>(7), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)</p>
