---
title: "nng_pub(7)"
name: "nng_pub"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_pub/"
description: "nng_pub – publisher protocol"
---

<p>nng_pub – publisher protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/pubsub0/pub.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pub</i> protocol is one half of a publisher/subscriber pattern. In this pattern, a publisher sends data, which is broadcast to all subscribers. The subscribing applications only see the data to which they have subscribed.</p>
<p>The <i>pub</i> protocol is the publisher side, and the <i>sub</i> protocol is the subscriber side.</p>

<p><br/>
<b>Note</b></p><p>In this implementation, the publisher delivers all messages to all <br/> subscribers. The subscribers maintain their own subscriptions, and filter them locally. Thus, this pattern should not be used in an attempt to reduce bandwidth consumption.</p>
 <p>The topics that subscribers subscribe to is just the first part of the message body. Applications should construct their messages accordingly.</p> <h3>Socket Operations</h3>
<p>The nng_pub0_open() functions create a publisher socket. This socket may be used to send messages, but is unable to receive them. Attempts to receive messages will result in NNG_ENOTSUP.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>The <i>pub</i> protocol has no protocol-specific options.</p> <h3>Protocol Headers</h3>
<p>The <i>pub</i> protocol has no protocol-specific headers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_pub_open/">nng_pub_open</a>(3), nng_sub(7), nng(7)</p>
