---
title: "nng_send_aio(3)"
name: "nng_send_aio"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_send_aio/"
description: "nng_send_aio – send message asynchronously"
---

<p>nng_send_aio – send message asynchronously</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_send_aio(nng_socket s, nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_send_aio() sends a message using the socket <i>s</i> asynchronously.</p>
<p>The message to send must have previously been set on the <i>aio</i> using the nng_aio_set_msg() function. The function assumes ownership of the message.</p>
<p>If the message was successfully queued for delivery to the socket, then the <i>aio</i> will be completed, and nng_aio_result() will return zero. In this case the socket will dispose of the message when it is finished with it.</p>

<p><br/>
<b>Note</b></p><p>The operation will be completed, and the callback associated <br/> with the <i>aio</i> executed, as soon as the socket accepts the message for sending. This does <i>not</i> indicate that the message was actually delivered, as it may still be buffered in the sending socket, buffered in the receiving socket, or in flight over physical media.</p>
 <p>If the operation fails for any reason (including cancellation or timeout), then the <i>aio</i> callback will be executed and nng_aio_result() will return a non-zero error status. In this case, the callback has a responsibility to retrieve the message from the <i>aio</i> with nng_aio_get_msg() and dispose of it appropriately. (This may include retrying the send operation on the same or a different socket, or deallocating the message with nng_msg_free().)</p>

<p><br/>
<b>Note</b></p><p>The semantics of what sending a message means varies from protocol to <br/> protocol, so examination of the protocol documentation is encouraged. (For example, with a <i>pub</i> socket the data is broadcast, so that any peers who have a suitable subscription will be able to receive it using nng_recv() or a similar function.) Furthermore, some protocols may not support sending (such as <i>sub</i>) or may require other conditions. (For example, <i>rep</i> sockets cannot normally send data, which are responses to requests, until they have first received a request.)</p>
 <h2>RETURN VALUES</h2>
<p>None. (The operation completes asynchronously.)</p> <h2>ERRORS</h2>
<p>NNG_ECANCELED</p>
<p>The operation was aborted.</p>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is not open.</p>
<p>NNG_EMSGSIZE</p>
<p>The message is too large.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol for socket <i>s</i> does not support sending.</p>
<p>NNG_ESTATE</p>
<p>The socket <i>s</i> cannot send data in this state.</p>
<p>NNG_ETIMEDOUT</p>
<p>The send timeout expired.</p> <h2>SEE ALSO</h2>
<p>nng_aio_get_msg(3), nng_aio_set_msg(3), nng_msg_alloc(3), nng_strerror(3), nng_aio(5), nng_msg(5), nng_socket(5), nng(7)</p>
