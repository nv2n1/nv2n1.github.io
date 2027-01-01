---
title: "nng_recvmsg(3)"
name: "nng_recvmsg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_recvmsg/"
description: "nng_recvmsg – receive a message"
---

<p>nng_recvmsg – receive a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_recvmsg(nng_socket s, nng_msg **msgp, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_recvmsg() receives a message on socket <i>s</i>, storing the received message at the location pointed to by <i>msgp</i>.</p>

<p><br/>
<b>Tip</b></p><p>Using this function gives access to the message structure, and thus may <br/> offer more functionality than the simpler nng_recv() function.</p>
 <p>The <i>flags</i> may contain the following value:</p>
<p>NNG_FLAG_NONBLOCK</p>
<p>The function returns immediately, even if no message is available. Without this flag, the function will wait until a message is received by the socket <i>s</i>, or any configured timer expires.</p>

<p><br/>
<b>Note</b></p><p>The semantics of what receiving a message means vary from protocol to <br/> protocol, so examination of the protocol documentation is encouraged. (For example, with an <i>req</i> socket a message may only be received after a request has been sent, and an <i>sub</i> socket may only receive messages corresponding to topics to which it has subscribed.) Furthermore, some protocols may not support receiving data at all, such as <i>pub</i>.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EAGAIN</p>
<p>The operation would block, but NNG_FLAG_NONBLOCK was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_EINVAL</p>
<p>An invalid set of <i>flags</i> was specified.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol for socket <i>s</i> does not support receiving.</p>
<p>NNG_ESTATE</p>
<p>The socket <i>s</i> cannot receive data in this state.</p>
<p>NNG_ETIMEDOUT</p>
<p>The operation timed out.</p> <h2>SEE ALSO</h2>
<p>nng_msg_free(3), nng_recv(3), nng_sendmsg(3), nng_strerror(3), nng_socket(5), nng(7)</p>
