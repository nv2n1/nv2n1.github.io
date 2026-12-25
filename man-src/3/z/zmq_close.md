---
title: "zmq_close(3)"
name: "zmq_close"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_close/"
description: "zmq_close – close 0MQ socket"
---

<p>zmq_close – close 0MQ socket</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_close (void *socket);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_close()</i> function shall destroy the socket referenced by the <i>socket</i> argument. Any outstanding messages physically received from the network but not yet received by the application with <i>zmq_recv()</i> shall be discarded. The behaviour for discarding messages sent by the application with <i>zmq_send()</i> but not yet physically transferred to the network depends on the value of the <i>ZMQ_LINGER</i> socket option for the specified <i>socket</i>.</p>
<p><i>zmq_close()</i> must be called exactly once for each socket. If it is never called, <i>zmq_ctx_term()</i> will block forever. If it is called multiple times for the same socket or if <i>socket</i> does not point to a socket, the behaviour is undefined.</p>

<p><br/>
<b>Note</b></p><p>The default setting of <i>ZMQ_LINGER</i> does not discard unsent messages; this behaviour may cause the application to block when calling <i>zmq_ctx_term()</i>. For details refer to <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) and <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3).</p>
 
<p><br/>
<b>Note</b></p><p>This API will complete asynchronously, so not everything will be deallocated after it returns. See above for details about linger.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_close()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
