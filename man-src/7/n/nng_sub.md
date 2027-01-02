---
title: "nng_sub(7)"
name: "nng_sub"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_sub/"
description: "nng_sub – subscriber protocol"
---

<p>nng_sub – subscriber protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/protocol/pubsub0/sub.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sub</i> protocol is one half of a publisher/subscriber pattern. In this pattern, a publisher sends data, which is broadcast to all subscribers. The subscribing applications only see the data to which they have subscribed.</p>
<p>The <i>sub</i> protocol is the subscriber side, and the <i>pub</i> protocol is the publisher side.</p>

<p><br/>
<b>Note</b></p><p>In this implementation, the publisher delivers all messages to all <br/> subscribers. The subscribers maintain their own subscriptions, and filter them locally. Thus, this pattern should not be used in an attempt to reduce bandwidth consumption.</p>
 <p>The topics that subscribers subscribe to is just the first part of the message body. Applications should construct their messages accordingly.</p> <h3>Socket Operations</h3>
<p>The nng_sub0_open() functions create a subscriber socket. This socket may be used to receive messages, but is unable to send them. Attempts to send messages will result in NNG_ENOTSUP.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>The following protocol-specific options are available.</p>
<p>NNG_OPT_SUB_SUBSCRIBE</p>
<p>This option registers a topic that the subscriber is interested in. The option is write-only, and takes an array of bytes, of arbitrary size. Each incoming message is checked against the list of subscribed topics. If the body begins with the entire set of bytes in the topic, then the message is accepted. If no topic matches, then the message is discarded.</p>
<p><br/>
<b>Note</b></p><p>This option is deprecated. New applications should use <br/> nng_sub0_socket_subscribe or nng_sub0_ctx_subscribe functions.</p>
 
<p><br/>
<b>Note</b></p><p>This option is a byte array. Thus if you use <br/> nng_setopt_string() the NUL terminator byte will be included in the topic. If that isn’t desired, consider using nng_setopt() and using strlen() of the topic as the topic size.</p>
 
<p><br/>
<b>Tip</b></p><p>To receive all messages, an empty topic (zero length) can be used.</p>
 <p>NNG_OPT_SUB_UNSUBSCRIBE</p>
<p>This option, also write-only, removes a topic from the subscription list. Note that if the topic was not previously subscribed to with NNG_OPT_SUB_SUBSCRIBE then an NNG_ENOENT error will result. + NOTE: This option is deprecated. New applications should use nng_sub0_socket_unsubscribe or nng_sub0_ctx_unsubscribe functions.</p>
<p>NNG_OPT_SUB_PREFNEW</p>
<p>(bool) This read/write option specifies the behavior of the subscriber when the queue is full. When true (the default), the subscriber will make room in the queue by removing the oldest message. When false, the subscriber will reject messages if the message queue does not have room.</p> <h3>Protocol Headers</h3>
<p>The <i>sub</i> protocol has no protocol-specific headers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_sub_open/">nng_sub_open</a>(3), nng_sub_subscribe(3), nng_pub(7), nng(7)</p>
