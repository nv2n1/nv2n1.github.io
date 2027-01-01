---
title: "nng_msg_get_pipe(3)"
name: "nng_msg_get_pipe"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_get_pipe/"
description: "nng_msg_get_pipe – get pipe for message"
---

<p>nng_msg_get_pipe – get pipe for message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
nng_pipe nng_msg_get_pipe(nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_get_pipe() returns the nng_pipe object associated with message <i>msg</i>. On receive, this is the pipe from which a message was received. On transmit, this would be the pipe that the message should be delivered to, if a specific peer is required.</p>

<p><br/>
<b>Note</b></p><p>Not all protocols support overriding the destination pipe.</p>
 <p>The most usual use case for this is to obtain information about the peer from which the message was received. This can be used to provide different behaviors for different peers, such as a higher level of authentication for peers located on an untrusted network. The nng_pipe_getopt() function is useful in this situation.</p> <h2>RETURN VALUES</h2>
<p>This function returns the pipe associated with this message, which will be a positive value. If the pipe is non-positive, then that indicates that no specific pipe is associated with the message.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_set_pipe(3), nng_pipe_getopt(3), nng(7)</p>
