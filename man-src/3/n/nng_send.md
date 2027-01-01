---
title: "nng_send(3)"
name: "nng_send"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_send/"
description: "nng_send – send data"
---

<p>nng_send – send data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_send(nng_socket s, void *data, size_t size, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_send() function sends a message containing the <i>data</i> of length <i>size</i> using the socket <i>s</i>.</p>

<p><br/>
<b>Note</b></p><p>The semantics of what sending a message means vary from protocol to <br/> protocol, so examination of the protocol documentation is encouraged. (For example, with an <i>pub</i> socket the data is broadcast, so that any peers who have a suitable subscription will be able to receive it using nng_recv() or a similar function.) Furthermore, some protocols may not support sending data (such as <i>sub</i>) or may require other conditions. (For example, <i>rep</i> sockets cannot normally send data, which are responses to requests, until they have first received a request.)</p>
 <p>The <i>flags</i> may contain either of (or neither of) the following values:</p>
<p>NNG_FLAG_NONBLOCK</p>
<p>The function returns immediately, regardless of whether the socket is able to accept the data or not. If the socket is unable to accept the data (such as if backpressure exists because the peers are consuming messages too slowly, or no peer is present), then the function will return with NNG_EAGAIN. If this flag is not specified, then the function will block if such a condition exists.</p>
<p>NNG_FLAG_ALLOC</p>
<p>The <i>data</i> was allocated using nng_alloc(), or was obtained from a call to nng_recv() with the NNG_FLAG_ALLOC flag. If this function returns success, then the <i>data</i> is &quot;owned&quot; by the function, and it will assume responsibility for calling nng_free() when it is no longer needed. In the absence of this flag, the <i>data</i> is copied by the implementation before the function returns to the caller.</p>

<p><br/>
<b>Note</b></p><p>The NNG_FLAG_ALLOC flag is deprecated and may be removed in a future release. <br/> Applications should use nng_sendmsg() for zero copy performance improvements.</p>
 
<p><br/>
<b>Note</b></p><p>Regardless of the presence or absence of NNG_FLAG_NONBLOCK, there may <br/> be queues between the sender and the receiver. Furthermore, there is no guarantee that the message has actually been delivered. Finally, with some protocols, the semantic is implicitly NNG_FLAG_NONBLOCK, such as with <i>pub</i> sockets, which are best-effort delivery only.</p>
 
<p><br/>
<b>Important</b></p><p>When using NNG_FLAG_ALLOC, it is important that the value of <i>size</i> <br/> match the actual allocated size of the data. Using an incorrect size results in unspecified behavior, which may include heap corruption, program crashes, or trans-dimensional mutation of the program’s author.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EAGAIN</p>
<p>The operation would block, but NNG_FLAG_NONBLOCK was specified.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_EINVAL</p>
<p>An invalid set of <i>flags</i> was specified.</p>
<p>NNG_EMSGSIZE</p>
<p>The value of <i>size</i> is too large.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol for socket <i>s</i> does not support sending.</p>
<p>NNG_ESTATE</p>
<p>The socket <i>s</i> cannot send data in this state.</p>
<p>NNG_ETIMEDOUT</p>
<p>The operation timed out.</p> <h2>SEE ALSO</h2>
<p>nng_alloc(3), nng_free(3), nng_recv(3), nng_sendmsg(3), nng_strerror(3), nng_socket(5), nng(7)</p>
