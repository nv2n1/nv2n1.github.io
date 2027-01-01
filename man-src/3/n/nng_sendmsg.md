---
title: "nng_sendmsg(3)"
name: "nng_sendmsg"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_sendmsg/"
description: "nng_sendmsg – send message"
---

<p>nng_sendmsg – send message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_sendmsg(nng_socket s, nng_msg *msg, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_sendmsg() sends message <i>msg</i> using the socket <i>s</i>.</p>
<p>If the function returns zero, indicating it has accepted the message for delivery, then the <i>msg</i> is owned by the socket <i>s</i>, and the caller must not make any further use of it. The socket will free the message when it is finished.</p>
<p>If the function returns non-zero, then it is the caller’s responsibility to dispose of the <i>msg</i>, which may include freeing it, sending it to another socket, or simply trying again later.</p>

<p><br/>
<b>Tip</b></p><p>Using this function gives access to the message structure, and may <br/> offer more functionality than the simpler nng_send() function.</p>
 
<p><br/>
<b>Note</b></p><p>The semantics of what sending a message means vary from protocol to <br/> protocol, so examination of the protocol documentation is encouraged. (For example, with a <i>pub</i> socket the data is broadcast, so that any peers who have a suitable subscription will be able to receive it using nng_recv() or a similar function.) Furthermore, some protocols may not support sending (such as <i>sub</i>) or may require other conditions. (For example, <i>rep</i> sockets cannot normally send data, which are responses to requests, until they have first received a request.)</p>
 <p>The <i>flags</i> may contain the following value:</p>
<p>NNG_FLAG_NONBLOCK</p>
<p>The function returns immediately, regardless of whether the socket is able to accept the data or not. If the socket is unable to accept the data (such as if backpressure exists because the peers are consuming messages too slowly, or no peer is present), then the function will return with NNG_EAGAIN. If this flag is not specified, then the function will block if such a condition exists.</p>

<p><br/>
<b>Note</b></p><p>Regardless of the presence or absence of NNG_FLAG_NONBLOCK, there may <br/> be queues between the sender and the receiver. Furthermore, there is no guarantee that the message has actually been delivered. Finally, with some protocols, the semantic is implicitly NNG_FLAG_NONBLOCK, such as with <i>pub</i> sockets, which are best-effort delivery only.</p>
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
<p>nng_msg_alloc(3), nng_recvmsg(3), nng_send(3), nng_strerror(3), nng_msg(5), nng_socket(5), nng(7)</p>
