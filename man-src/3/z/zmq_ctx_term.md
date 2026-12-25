---
title: "zmq_ctx_term(3)"
name: "zmq_ctx_term"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_ctx_term/"
description: "zmq_ctx_term – terminate a 0MQ context"
---

<p>zmq_ctx_term – terminate a 0MQ context</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_ctx_term (void *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_ctx_term()</i> function shall destroy the 0MQ context <i>context</i>.</p>
<p>Context termination is performed in the following steps:</p>

<p>1.Any blocking operations currently in progress on sockets open within <i>context</i> shall return immediately with an error code of ETERM. With the exception of <i>zmq_close()</i>, any further operations on sockets open within <i>context</i> shall fail with an error code of ETERM.</p>

<p>2.After interrupting all blocking calls, <i>zmq_ctx_term()</i> shall <i>block</i> until the following conditions are satisfied:</p>
<p>•All sockets open within <i>context</i> have been closed with <i>zmq_close()</i>.</p>

<p>•For each socket within <i>context</i>, all messages sent by the application with <i>zmq_send()</i> have either been physically transferred to a network peer, or the socket’s linger period set with the <i>ZMQ_LINGER</i> socket option has expired.</p> <p>For further details regarding socket linger behaviour refer to the <i>ZMQ_LINGER</i> option in <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3).</p>
<p>This function replaces the deprecated functions <b>zmq_term</b>(3) and <b>zmq_ctx_destroy</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_ctx_term()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EFAULT</b></p>
<p>The provided <i>context</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>Termination was interrupted by a signal. It can be restarted if needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7) <b>zmq_init</b>(3) <b><a href="/docs/linux/man/3-zmq_close/">zmq_close</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
