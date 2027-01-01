---
title: "nng_msg_set_pipe(3)"
name: "nng_msg_set_pipe"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_set_pipe/"
description: "nng_msg_set_pipe – set pipe for message"
---

<p>nng_msg_set_pipe – set pipe for message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_msg_set_pipe(nng_msg *msg, nng_pipe p);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_set_pipe() sets the pipe associated with message <i>m</i> to <i>p</i>. This is most often useful when used with protocols that support directing a message to a specific peer. For example the <i>pair</i> version 1 protocol can do this when NNG_OPT_PAIR1_POLY mode is set.</p>

<p><br/>
<b>Note</b></p><p>Not all protocols support overriding the destination pipe.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_get_pipe(3), nng_pipe_getopt(3), nng_msg(5), nng(7)</p>
