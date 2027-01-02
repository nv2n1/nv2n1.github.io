---
title: "nng_pipe(5)"
name: "nng_pipe"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_pipe/"
description: "nng_pipe – communications pipe"
---

<p>nng_pipe – communications pipe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_pipe_s nng_pipe;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_pipe is a handle to a pipe object, which can be thought of as a single connection. (In most cases this is actually the case — the pipe is an abstraction for a single TCP or IPC connection.) Pipes are associated with either the listener or dialer that created them, and therefore are also automatically associated with a single socket.</p>

<p><br/>
<b>Important</b></p><p>The nng_pipe structure is always passed by value (both <br/> for input parameters and return values), and should be treated opaquely. Passing structures this way gives the compiler a chance to perform accurate type checks in functions passing values of this type.</p>
 
<p><br/>
<b>Tip</b></p><p>Most applications should never concern themselves with individual pipes. <br/> However it is possible to access a pipe when more information about the source of a message is needed, or when more control is required over message delivery.</p>
 <p>Pipe objects are created by dialers (nng_dialer objects) and listeners (nng_listener objects).</p>
<p>Pipe objects may be destroyed by the nng_pipe_close() function. They are also closed when the dialer or listener that created them is closed, or when the remote peer closes the underlying connection.</p> <h3>Initialization</h3>
<p>A pipe may be initialized using the macro NNG_PIPE_INITIALIZER before it is opened, to prevent confusion with valid open pipes.</p>
<p>For example:</p>
 <pre>nng_pipe p = NNG_PIPE_INITIALIZER;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_msg_get_pipe/">nng_msg_get_pipe</a>(3), <a href="/docs/linux/man/3-nng_pipe_close/">nng_pipe_close</a>(3), <a href="/docs/linux/man/3-nng_pipe_getopt/">nng_pipe_getopt</a>(3), <a href="/docs/linux/man/3-nng_pipe_dialer/">nng_pipe_dialer</a>(3), <a href="/docs/linux/man/3-nng_pipe_id/">nng_pipe_id</a>(3), <a href="/docs/linux/man/3-nng_pipe_listener/">nng_pipe_listener</a>(3), <a href="/docs/linux/man/3-nng_pipe_socket/">nng_pipe_socket</a>(3), nng_dialer(5), nng_listener(5), nng_options(5), nng(7)</p>
