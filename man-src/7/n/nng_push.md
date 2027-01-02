---
title: "nng_push(7)"
name: "nng_push"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_push/"
description: "nng_push – push protocol"
---

<p>nng_push – push protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/pipeline0/push.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>push</i> protocol is one half of a pipeline pattern. The other side is the <i>pull</i> protocol.</p>
<p>In the pipeline pattern, pushers distribute messages to pullers. Each message sent by a pusher will be sent to one of its peer pullers, chosen in a round-robin fashion from the set of connected peers available for receiving. This property makes this pattern useful in load-balancing scenarios.</p> <h3>Socket Operations</h3>
<p>The nng_push0_open() call creates a pusher socket. This socket may be used to send messages, but is unable to receive them. Attempts to receive messages will result in NNG_ENOTSUP.</p>
<p>Send operations will observe flow control (back-pressure), so that only peers capable of accepting a message will be considered. If no peer is available to receive a message, then the send operation will wait until one is available, or the operation times out.</p>

<p><br/>
<b>Note</b></p><p>Although the pipeline protocol honors flow control, and attempts <br/> to avoid dropping messages, no guarantee of delivery is made. Furthermore, as there is no capability for message acknowledgment, applications that need reliable delivery are encouraged to consider the <i>req</i> protocol instead.</p>
 <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>NNG_OPT_SENDBUF</p>
<p>(int, 0 - 8192) Normally this is set to zero, indicating that send operations are unbuffered. In unbuffered operation, send operations will wait until a suitable peer is available to receive the message. If this is set to a positive value (up to 8192), then an intermediate buffer is provided for the socket with the specified depth (in messages).</p>

<p><br/>
<b>Note</b></p><p>Transport layer buffering may occur in addition to any socket <br/> buffer determined by this option.</p>
 <h3>Protocol Headers</h3>
<p>The <i>push</i> protocol has no protocol-specific headers.</p> <h2>SEE ALSO</h2>
<p>nng_push(3), nng_pull(7), nng_req(7), nng(7)</p>
