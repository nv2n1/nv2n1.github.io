---
title: "nng_recv(3)"
name: "nng_recv"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_recv/"
description: "nng_recv – recv data"
---

<p>nng_recv – recv data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_recv(nng_socket s, void *data, size_t *sizep, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_recv() receives a message.</p>
<p>The <i>flags</i> is a bit mask that may contain any of the following values:</p>
<p>NNG_FLAG_NONBLOCK</p>
<p>The function returns immediately, even if no message is available. Without this flag, the function will wait until a message is received by the socket <i>s</i>, or any configured timer expires.</p>
<p>NNG_FLAG_ALLOC</p>
<p>If this flag is present, then a zero-copy mode is used. In this case the caller must set the value of <i>data</i> to the location of another pointer (of type void *), and the <i>sizep</i> pointer must be set to a location to receive the size of the message body. The function will then allocate a message buffer (as if by nng_alloc()), fill it with the message body, and store it at the address referenced by <i>data</i>, and update the size referenced by <i>sizep</i>. The caller is responsible for disposing of the received buffer either by the nng_free() function or passing the message (also with the NNG_FLAG_ALLOC flag) in a call to nng_send().</p>
<p>If the special flag NNG_FLAG_ALLOC (see above) is not specified, then the caller must set <i>data</i> to a buffer to receive the message body content, and must store the size of that buffer at the location pointed to by <i>sizep</i>. When the function returns, if it is successful, the size at <i>sizep</i> will be updated with the actual message body length copied into <i>data</i>.</p>

<p><br/>
<b>Note</b></p><p>The NNG_FLAG_ALLOC flag is deprecated and may be removed in a future release. <br/> Applications should use nng_recvmsg() for zero copy performance improvements.</p>
 
<p><br/>
<b>Note</b></p><p>The semantics of what receiving a message means vary from protocol to <br/> protocol, so examination of the protocol documentation is encouraged. (For example, with a <i>req</i> socket a message may only be received after a request has been sent, and a <i>sub</i> socket may only receive messages corresponding to topics to which it has subscribed.) Furthermore, some protocols may not support receiving data at all, such as <i>pub</i>.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EAGAIN</p>
<p>The operation would block, but NNG_FLAG_NONBLOCK was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_EINVAL</p>
<p>An invalid set of <i>flags</i> was specified.</p>
<p>NNG_EMSGSIZE</p>
<p>The received message did not fit in the size provided.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol for socket <i>s</i> does not support receiving.</p>
<p>NNG_ESTATE</p>
<p>The socket <i>s</i> cannot receive data in this state.</p>
<p>NNG_ETIMEDOUT</p>
<p>The operation timed out.</p> <h2>SEE ALSO</h2>
<p>nng_alloc(3), nng_free(3), nng_recvmsg(3), nng_send(3), nng_strerror(3), nng(7)</p>
