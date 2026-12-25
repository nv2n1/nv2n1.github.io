---
title: "zmq_ctx_get(3)"
name: "zmq_ctx_get"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_ctx_get/"
description: "zmq_ctx_get – get context options"
---

<p>zmq_ctx_get – get context options</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_ctx_get (void *context, int
    option_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_ctx_get()</i> function shall return the option specified by the <i>option_name</i> argument.</p>
<p>The <i>zmq_ctx_get()</i> function accepts the following option names:</p> <h3>ZMQ_IO_THREADS: Get number of I/O threads</h3>
<p>The <i>ZMQ_IO_THREADS</i> argument returns the size of the 0MQ thread pool for this context.</p> <h3>ZMQ_MAX_SOCKETS: Get maximum number of sockets</h3>
<p>The <i>ZMQ_MAX_SOCKETS</i> argument returns the maximum number of sockets allowed for this context.</p> <h3>ZMQ_MAX_MSGSZ: Get maximum message size</h3>
<p>The <i>ZMQ_MAX_MSGSZ</i> argument returns the maximum size of a message allowed for this context. Default value is INT_MAX.</p> <h3>ZMQ_ZERO_COPY_RECV: Get message decoding strategy</h3>
<p>The <i>ZMQ_ZERO_COPY_RECV</i> argument return whether message decoder uses a zero copy strategy when receiving messages. Default value is 1. NOTE: in DRAFT state, not yet available in stable releases.</p> <h3>ZMQ_SOCKET_LIMIT: Get largest configurable number of sockets</h3>
<p>The <i>ZMQ_SOCKET_LIMIT</i> argument returns the largest number of sockets that <b><a href="/docs/linux/man/3-zmq_ctx_set/">zmq_ctx_set</a></b>(3) will accept.</p> <h3>ZMQ_IPV6: Set IPv6 option</h3>
<p>The <i>ZMQ_IPV6</i> argument returns the IPv6 option for the context.</p> <h3>ZMQ_BLOCKY: Get blocky setting</h3>
<p>The <i>ZMQ_BLOCKY</i> argument returns 1 if the context will block on terminate, zero if the &quot;block forever on context termination&quot; gambit was disabled by setting ZMQ_BLOCKY to false on all new contexts.</p> <h3>ZMQ_THREAD_SCHED_POLICY: Get scheduling policy for I/O threads</h3>
<p>The <i>ZMQ_THREAD_SCHED_POLICY</i> argument returns the scheduling policy for internal context’s thread pool.</p> <h3>ZMQ_THREAD_NAME_PREFIX: Get name prefix for I/O threads</h3>
<p>The <i>ZMQ_THREAD_NAME_PREFIX</i> argument gets the numeric prefix of each thread created for the internal context’s thread pool.</p> <h3>ZMQ_MSG_T_SIZE: Get the zmq_msg_t size at runtime</h3>
<p>The <i>ZMQ_MSG_T_SIZE</i> argument returns the size of the zmq_msg_t structure at runtime, as defined in the include/zmq.h public header. This is useful for example for FFI bindings that can’t simply do a sizeof().</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_ctx_get()</i> function returns a value of 0 or greater if successful. Otherwise it returns -1 and sets <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested option <i>option_name</i> is unknown.</p>
<p><b>EFAULT</b></p>
<p>The provided <i>context</i> is invalid.</p> <h2>EXAMPLE</h2>
<p><b>Setting a limit on the number of sockets</b>.</p>
 <pre>void *context = zmq_ctx_new ();
zmq_ctx_set (context, ZMQ_MAX_SOCKETS, 256);
int max_sockets = zmq_ctx_get (context, ZMQ_MAX_SOCKETS);
assert (max_sockets == 256);</pre> <p><b>Switching off the context deadlock gambit</b>.</p>
 <pre>zmq_ctx_set (ctx, ZMQ_BLOCKY, false);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_ctx_set/">zmq_ctx_set</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
