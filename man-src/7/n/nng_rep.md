---
title: "nng_rep(7)"
name: "nng_rep"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_rep/"
description: "nng_rep – reply protocol"
---

<p>nng_rep – reply protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/reqrep0/rep.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rep</i> protocol is one half of a request/reply pattern. In this pattern, a requester sends a message to one replier, who is expected to reply. The request is resent if no reply arrives, until a reply is received or the request times out.</p>

<p><br/>
<b>Tip</b></p><p>This protocol is useful in setting up RPC-like services. <br/> It is also reliable, in that a requester will keep retrying until a reply is received.</p>
 <p>The <i>rep</i> protocol is the replier side, and the <i>req</i> protocol is the requester side.</p> <h3>Socket Operations</h3>
<p>The nng_rep0_open() functions create a replier socket. This socket may be used to receive messages (requests), and then to send replies.</p>
<p>Generally a reply can only be sent after receiving a request.</p>
<p>Send operations will result in NNG_ESTATE if no corresponding request was previously received.</p>
<p>Likewise, only one receive operation may be pending at a time. Any additional concurrent receive operations will result in NNG_ESTATE.</p>
<p>Raw mode sockets ignore all these restrictions.</p> <h3>Context Operations</h3>
<p>This protocol supports the creation of contexts for concurrent use cases using nng_ctx_open().</p>
<p>Each context may have at most one outstanding request, and operates independently of the others. The restrictions for order of operations with sockets apply equally well for contexts, except that each context will be treated as if it were a separate socket.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>The <i>rep</i> protocol has no protocol-specific options.</p> <h3>Protocol Headers</h3>
<p>The <i>rep</i> protocol uses a <i>backtrace</i> in the header. This is more fully documented in the <i>req</i> manual.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_rep_open/">nng_rep_open</a>(3), nng(7), nng_req(7)</p>
