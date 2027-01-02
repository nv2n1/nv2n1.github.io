---
title: "nng_req(7)"
name: "nng_req"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_req/"
description: "nng_req – request protocol"
---

<p>nng_req – request protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/reqrep0/req.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>req</i> protocol is one half of a request/reply pattern. In this pattern, a requester sends a message to one replier, who is expected to reply. The request is resent if no reply arrives, until a reply is received or the request times out.</p>

<p><br/>
<b>Tip</b></p><p>This protocol is useful in setting up RPC-like services. <br/> It is also &quot;reliable&quot;, in that a the requester will keep retrying until a reply is received.</p>
 
<p><br/>
<b>Note</b></p><p>Because requests are resent, it is important that they be idempotent <br/> to ensure predictable and repeatable behavior even in the face of duplicated requests, which can occur (for example if a reply message is lost for some reason.)</p>
 
<p>The requester generally only has one outstanding request at a time unless in raw mode (via NNG_OPT_RAW), and it will generally attempt to spread work requests to different peer repliers.</p>

<p><br/>
<b>Tip</b></p><p>This property, when combined with nng_device() <br/> can help provide a degree of load-balancing.</p>
 <p>The <i>req</i> protocol is the requester side, and the <i>rep</i> protocol is the replier side.</p> <h3>Socket Operations</h3>
<p>The nng_req0_open() functions create a requester socket. This socket may be used to send messages (requests), and then to receive replies.</p>
<p>Generally a reply can only be received after sending a request. (Attempts to receive a message will result in NNG_ESTATE if there is no outstanding request.)</p>
<p>Furthermore, only a single receive operation may be pending at a time. Attempts to post more receive operations concurrently will result in NNG_ESTATE.</p>
<p>Requests may be canceled by sending a different request. This will cause the requester to discard any reply from the earlier request, but it will not stop a replier from processing a request it has already received or terminate a request that has already been placed on the wire.</p>
<p>Raw mode sockets ignore all these restrictions.</p> <h3>Context Operations</h3>
<p>This protocol supports the creation of contexts for concurrent use cases using nng_ctx_open().</p>
<p>The NNG_OPT_REQ_RESENDTIME value may be configured differently on contexts created this way.</p>
<p>Each context may have at most one outstanding request, and operates independently from the others.</p>
<p>The restrictions for order of operations with sockets apply equally well for contexts, except that each context will be treated as if it were a separate socket.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>The following protocol-specific option is available.</p>
<p>NNG_OPT_REQ_RESENDTIME</p>
<p>(nng_duration) When a new request is started, a timer of this duration is also started. If no reply is received before this timer expires, then the request will be resent.</p><p>(Requests are also automatically resent if the peer to whom the original request was sent disconnects, or if a peer becomes available while the requester is waiting for an available peer.)</p>
<p>Resending may be deferred up to the value of the NNG_OPT_RESENDTICK parameter.</p> <p>NNG_OPT_REQ_RESENDTICK</p>
<p>(nng_duration) This is the granularity of the clock that is used to check for resending. The default is a second. Setting this to a higher rate will allow for more timely resending to occur, but may incur significant additional overhead when the socket has many outstanding requests (contexts).</p><p>When there are no requests outstanding that have a resend set, then the clock does not tick at all.</p>
<p>This option is shared for all contexts on a socket, and is only available for the socket itself.</p> <h3>Protocol Headers</h3>
<p>This protocol uses a <i>backtrace</i> in the header. This form uses a stack of 32-bit big-endian identifiers. There <b>must</b> be at least one identifier, the <i>request ID</i>, which will be the last element in the array, and <b>must</b> have the most significant bit set.</p>
<p>There may be additional <i>peer ID</i>s preceding the request ID. These will be distinguishable from the request ID by having their most significant bit clear.</p>
<p>When a request message is received by a forwarding node (see nng_device()), the forwarding node prepends a 32-bit peer ID (which <b>must</b> have the most significant bit clear), which is the forwarder’s way of identifying the directly connected peer from which it received the message. (This peer ID, except for the most significant bit, has meaning only to the forwarding node itself.)</p>
<p>It may help to think of prepending a peer ID as pushing a peer ID onto the front of the stack of headers for the message. (It will use the peer ID it popped from the front to determine the next intermediate destination for the reply.)</p>
<p>When a reply message is created, it is created using the same headers that the request contained.</p>
<p>A forwarding node can pop the peer ID it originally pushed on the message, stripping it from the front of the message as it does so.</p>
<p>When the reply finally arrives back at the initiating requester, it should have only a single element in the message, which will be the request ID it originally used for the request.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_ctx_open/">nng_ctx_open</a>(3), <a href="/docs/linux/man/3-nng_device/">nng_device</a>(3), <a href="/docs/linux/man/3-nng_req_open/">nng_req_open</a>(3), nng_ctx(5), nng(7), nng_rep(7)</p>
