---
title: "zmq_ctx_shutdown(3)"
name: "zmq_ctx_shutdown"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_ctx_shutdown/"
description: "zmq_ctx_shutdown – shutdown a 0MQ context"
---

<p>zmq_ctx_shutdown – shutdown a 0MQ context</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_ctx_shutdown (void
  *context);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_ctx_shutdown()</i> function shall shutdown the 0MQ context <i>context</i>.</p>
<p>Context shutdown will cause any blocking operations currently in progress on sockets open within <i>context</i> to return immediately with an error code of ETERM. With the exception of <i>zmq_close()</i>, any further operations on sockets open within <i>context</i> shall fail with an error code of ETERM. No further sockets can be created using <i>zmq_socket()</i> on a context for which <i>zmq_ctx_shutdown()</i> has been called, it will return and set errno to ETERM.</p>
<p>This function is optional, client code is still required to call the <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3) function to free all resources allocated by zeromq.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_ctx_shutdown()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EFAULT</b></p>
<p>The provided <i>context</i> was invalid.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7) <b>zmq_init</b>(3) <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3) <b><a href="/docs/linux/man/3-zmq_close/">zmq_close</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
