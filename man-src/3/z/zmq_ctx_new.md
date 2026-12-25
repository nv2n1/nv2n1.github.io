---
title: "zmq_ctx_new(3)"
name: "zmq_ctx_new"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_ctx_new/"
description: "zmq_ctx_new – create new 0MQ context"
---

<p>zmq_ctx_new – create new 0MQ context</p> <h2>SYNOPSIS</h2>
<pre><code>void *zmq_ctx_new ();</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_ctx_new()</i> function creates a new 0MQ <i>context</i>.</p>
<p>This function replaces the deprecated function <b>zmq_init</b>(3).</p>
<p><b>Thread safety</b>. A 0MQ <i>context</i> is thread safe and may be shared among as many application threads as necessary, without any additional locking required on the part of the caller.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_ctx_new()</i> function shall return an opaque handle to the newly created <i>context</i> if successful. Otherwise it shall return NULL and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EMFILE</b></p>
<p>The limit on the total number of open files has been reached and it wasn’t possible to create a new context.</p>
<p><b>EMFILE</b></p>
<p>The limit on the total number of open files in system has been reached and it wasn’t possible to create a new context.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7) <b><a href="/docs/linux/man/3-zmq_ctx_set/">zmq_ctx_set</a></b>(3) <b><a href="/docs/linux/man/3-zmq_ctx_get/">zmq_ctx_get</a></b>(3) <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
