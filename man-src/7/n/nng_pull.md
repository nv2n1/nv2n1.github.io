---
title: "nng_pull(7)"
name: "nng_pull"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_pull/"
description: "nng_pull – pull protocol"
---

<p>nng_pull – pull protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/pipeline0/pull.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pull</i> protocol is one half of a pipeline pattern. The other half is the <i>push</i> protocol.</p>
<p>In the pipeline pattern, pushers distribute messages to pullers. Each message sent by a pusher will be sent to one of its peer pullers, chosen in a round-robin fashion from the set of connected peers available for receiving. This property makes this pattern useful in load-balancing scenarios.</p> <h3>Socket Operations</h3>
<p>The nng_pull0_open() functions create a puller socket. This socket may be used to receive messages, but is unable to send them. Attempts to send messages will result in NNG_ENOTSUP.</p>
<p>When receiving messages, the <i>pull</i> protocol accepts messages as they arrive from peers. If two peers both have a message ready, the order in which messages are handled is undefined.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>The <i>pull</i> protocol has no protocol-specific options.</p> <h3>Protocol Headers</h3>
<p>The <i>pull</i> protocol has no protocol-specific headers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_pull_open/">nng_pull_open</a>(3), nng_push(7), nng(7),</p>
