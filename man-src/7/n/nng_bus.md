---
title: "nng_bus(7)"
name: "nng_bus"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_bus/"
description: "nng_bus – bus protocol"
---

<p>nng_bus – bus protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/protocol/bus0/bus.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>bus</i> protocol provides for building mesh networks where every peer is connected to every other peer. In this protocol, each message sent by a node is sent to every one of its directly connected peers.</p>

<p><br/>
<b>Tip</b></p><p>Messages are only sent to directly connected peers. <br/> This means that in the event that a peer is connected indirectly, it will not receive messages. When using this protocol to build mesh networks, it is therefore important that a <i>fully-connected</i> mesh network be constructed.</p>
 <p>All message delivery in this pattern is best-effort, which means that peers may not receive messages. Furthermore, delivery may occur to some, all, or none of the directly connected peers. (Messages are not delivered when peer nodes are unable to receive.) Hence, send operations will never block; instead if the message cannot be delivered for any reason it is discarded.</p>

<p><br/>
<b>Tip</b></p><p>In order to minimize the likelihood of message loss, this protocol <br/> should not be used for high throughput communications. Furthermore, the more traffic <i>in aggregate</i> that occurs across the topology, the more likely that message loss is to occur.</p>
 <h3>Socket Operations</h3>
<p>The nng_bus0_open() functions create a bus socket. This socket may be used to send and receive messages. Sending messages will attempt to deliver to each directly connected peer.</p> <h3>Protocol Versions</h3>
<p>Only version 0 of this protocol is supported. (At the time of writing, no other versions of this protocol have been defined.)</p> <h3>Protocol Options</h3>
<p>The <i>bus</i> protocol has no protocol-specific options.</p> <h3>Protocol Headers</h3>
<p>When using a <i>bus</i> socket in raw mode, received messages will contain the incoming pipe ID as the sole element in the header. If a message containing such a header is sent using a raw <i>bus</i> socket, then, the message will be delivered to all connected pipes <i>except</i> the one identified in the header. This behavior is intended for use with device configurations consisting of just a single socket. Such configurations are useful in the creation of rebroadcasters, and this capability prevents a message from being routed back to its source. If no header is present, then a message is sent to all connected pipes.</p>
<p>When using normal (cooked mode) <i>bus</i> sockets, no message headers are present.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_bus_open/">nng_bus_open</a>(3), nng(7)</p>
