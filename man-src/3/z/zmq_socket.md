---
title: "zmq_socket(3)"
name: "zmq_socket"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_socket/"
description: "zmq_socket – create 0MQ socket"
---

<p>zmq_socket – create 0MQ socket</p> <h2>SYNOPSIS</h2>
<pre><code>void *zmq_socket (void *context, int
    type);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_socket()</i> function shall create a 0MQ socket within the specified <i>context</i> and return an opaque handle to the newly created socket. The <i>type</i> argument specifies the socket type, which determines the semantics of communication over the socket.</p>
<p>The newly created socket is initially unbound, and not associated with any endpoints. In order to establish a message flow a socket must first be connected to at least one endpoint with <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3), or at least one endpoint must be created for accepting incoming connections with <b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3).</p>
<p><b>Key differences to conventional sockets</b>. Generally speaking, conventional sockets present a <i>synchronous</i> interface to either connection-oriented reliable byte streams (SOCK_STREAM), or connection-less unreliable datagrams (SOCK_DGRAM). In comparison, 0MQ sockets present an abstraction of an asynchronous <i>message queue</i>, with the exact queueing semantics depending on the socket type in use. Where conventional sockets transfer streams of bytes or discrete datagrams, 0MQ sockets transfer discrete <i>messages</i>.</p>
<p>0MQ sockets being <i>asynchronous</i> means that the timings of the physical connection setup and tear down, reconnect and effective delivery are transparent to the user and organized by 0MQ itself. Further, messages may be <i>queued</i> in the event that a peer is unavailable to receive them.</p>
<p>Conventional sockets allow only strict one-to-one (two peers), many-to-one (many clients, one server), or in some cases one-to-many (multicast) relationships. With the exception of <i>ZMQ_PAIR</i> and <i>ZMQ_CHANNEL</i>, 0MQ sockets may be connected <b>to multiple endpoints</b> using <i>zmq_connect()</i>, while simultaneously accepting incoming connections <b>from multiple endpoints</b> bound to the socket using <i>zmq_bind()</i>, thus allowing many-to-many relationships.</p>
<p><b>Thread safety</b>. 0MQ has both thread safe socket type and <i>not</i> thread safe socket types. Applications MUST NOT use a <i>not</i> thread safe socket from multiple threads under any circumstances. Doing so results in undefined behaviour.</p>
<p>Following are the thread safe sockets: * ZMQ_CLIENT * ZMQ_SERVER * ZMQ_DISH * ZMQ_RADIO * ZMQ_SCATTER * ZMQ_GATHER * ZMQ_PEER * ZMQ_CHANNEL</p>
<p><b>Socket types</b>. The following sections present the socket types defined by 0MQ, grouped by the general <i>messaging pattern</i> which is built from related socket types.</p> <h3>Client-server pattern</h3>
<p>The client-server pattern is used to allow a single <i>ZMQ_SERVER</i> <i>server</i> talk to one or more <i>ZMQ_CLIENT</i> <i>clients</i>. The client always starts the conversation, after which either peer can send messages asynchronously, to the other.</p>
<p>The client-server pattern is formally defined by <b>http://rfc.zeromq.org/spec:41</b>.</p>

<p><br/>
<b>Note</b></p><p>Server-client is still in draft phase.</p>
 <p><b>ZMQ_CLIENT</b> <br/>
</p> <p>A <i>ZMQ_CLIENT</i> socket talks to a <i>ZMQ_SERVER</i> socket. Either peer can connect, though the usual and recommended model is to bind the <i>ZMQ_SERVER</i> and connect the <i>ZMQ_CLIENT</i>.</p>
<p>If the <i>ZMQ_CLIENT</i> socket has established a connection, <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) will accept messages, queue them, and send them as rapidly as the network allows. The outgoing buffer limit is defined by the high water mark for the socket. If the outgoing buffer is full, or, for connection-oriented transports, if the ZMQ_IMMEDIATE option is set and there is no connected peer, <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) will block. The <i>ZMQ_CLIENT</i> socket will not drop messages.</p>
<p>When a <i>ZMQ_CLIENT</i> socket is connected to multiple <i>ZMQ_SERVER</i> sockets, outgoing messages are distributed between connected peers on a round-robin basis. Likewise, the <i>ZMQ_CLIENT</i> socket receives messages fairly from each connected peer. This usage is sensible only for stateless protocols.</p>
<p><i>ZMQ_CLIENT</i> sockets are threadsafe and can be used from multiple threads at the same time. Note that replies from a <i>ZMQ_SERVER</i> socket will go to the first client thread that calls <b><a href="/docs/linux/man/3-zmq_msg_recv/">zmq_msg_recv</a></b>(3). If you need to get replies back to the originating thread, use one <i>ZMQ_CLIENT</i> socket per thread.</p>

<p><br/>
<b>Note</b></p><p><i>ZMQ_CLIENT</i> sockets are threadsafe. They do not accept the ZMQ_SNDMORE option on sends not ZMQ_RCVMORE on receives. This limits them to single part data. The intention is to extend the API to allow scatter/gather of multi-part data.</p>
 <p><b>Table 1. Summary of ZMQ_CLIENT characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_SERVER</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Round-robin</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Block</td> </tr>
</table>
 <p><b>ZMQ_SERVER</b> <br/>
</p> <p>A <i>ZMQ_SERVER</i> socket talks to a set of <i>ZMQ_CLIENT</i> sockets. A <i>ZMQ_SERVER</i> socket can only reply to an incoming message: the <i>ZMQ_CLIENT</i> peer must always initiate a conversation.</p>
<p>Each received message has a <i>routing_id</i> that is a 32-bit unsigned integer. The application can fetch this with <b>zmq_msg_routing_id</b>(3). To send a message to a given <i>ZMQ_CLIENT</i> peer the application must set the peer’s <i>routing_id</i> on the message, using <b>zmq_msg_set_routing_id</b>(3).</p>
<p>If the <i>routing_id</i> is not specified, or does not refer to a connected client peer, the send call will fail with EHOSTUNREACH. If the outgoing buffer for the client peer is full, the send call shall block, unless ZMQ_DONTWAIT is used in the send, in which case it shall fail with EAGAIN. The <i>ZMQ_SERVER</i> socket shall not drop messages in any case.</p>

<p><br/>
<b>Note</b></p><p><i>ZMQ_SERVER</i> sockets are threadsafe. They do not accept the ZMQ_SNDMORE option on sends not ZMQ_RCVMORE on receives. This limits them to single part data. The intention is to extend the API to allow scatter/gather of multi-part data.</p>
 <p><b>Table 2. Summary of ZMQ_SERVER characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_CLIENT</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">See text</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Return EAGAIN</td> </tr>
</table>
 <h3>Radio-dish pattern</h3>
<p>The radio-dish pattern is used for one-to-many distribution of data from a single <i>publisher</i> to multiple <i>subscribers</i> in a fan out fashion.</p>
<p>Radio-dish is using groups (vs Pub-sub topics), Dish sockets can join a group and each message sent by Radio sockets belong to a group.</p>
<p>Groups are null terminated strings limited to 16 chars length (including null). The intention is to increase the length to 40 chars (including null). The encoding of groups shall be UTF8.</p>
<p>Groups are matched using exact matching (vs prefix matching of PubSub).</p>

<p><br/>
<b>Note</b></p><p>Radio-dish is still in draft phase.</p>
 <p><b>ZMQ_RADIO</b> <br/>
</p> <p>A socket of type <i>ZMQ_RADIO</i> is used by a <i>publisher</i> to distribute data. Each message belong to a group, a group is specified with <b>zmq_msg_set_group</b>(3). Messages are distributed to all members of a group. The <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) function is not implemented for this socket type.</p>
<p>When a <i>ZMQ_RADIO</i> socket enters the <i>mute</i> state due to having reached the high water mark for a <i>subscriber</i>, then any messages that would be sent to the <i>subscriber</i> in question shall instead be dropped until the mute state ends. The <i>zmq_send()</i> function shall never block for this socket type.</p>

<p><br/>
<b>Note</b></p><p><i>ZMQ_RADIO</i> sockets are threadsafe. They do not accept the ZMQ_SNDMORE option on sends. This limits them to single part data.</p>
 <p><b>Table 3. Summary of ZMQ_RADIO characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_DISH</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Send only</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Fan out</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Drop</td> </tr>
</table>
 <p><b>ZMQ_DISH</b> <br/>
</p> <p>A socket of type <i>ZMQ_DISH</i> is used by a <i>subscriber</i> to subscribe to groups distributed by a <i>radio</i>. Initially a <i>ZMQ_DISH</i> socket is not subscribed to any groups, use <b>zmq_join</b>(3) to join a group. To get the group the message belong to call <b>zmq_msg_group</b>(3). The <i>zmq_send()</i> function is not implemented for this socket type.</p>

<p><br/>
<b>Note</b></p><p><i>ZMQ_DISH</i> sockets are threadsafe. They do not accept ZMQ_RCVMORE on receives. This limits them to single part data.</p>
 <p><b>Table 4. Summary of ZMQ_DISH characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_RADIO</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Receive only</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr>
</table>
 <h3>Publish-subscribe pattern</h3>
<p>The publish-subscribe pattern is used for one-to-many distribution of data from a single <i>publisher</i> to multiple <i>subscribers</i> in a fan out fashion.</p>
<p>The publish-subscribe pattern is formally defined by <b>http://rfc.zeromq.org/spec:29</b>.</p>
<p><b>ZMQ_PUB</b> <br/>
</p> <p>A socket of type <i>ZMQ_PUB</i> is used by a <i>publisher</i> to distribute data. Messages sent are distributed in a fan out fashion to all connected peers. The <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) function is not implemented for this socket type.</p>
<p>When a <i>ZMQ_PUB</i> socket enters the <i>mute</i> state due to having reached the high water mark for a <i>subscriber</i>, then any messages that would be sent to the <i>subscriber</i> in question shall instead be dropped until the mute state ends. The <i>zmq_send()</i> function shall never block for this socket type.</p>
<p><b>Table 5. Summary of ZMQ_PUB characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_SUB</i>, <i>ZMQ_XSUB</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Send only</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Fan out</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Drop</td> </tr>
</table>
 <p><b>ZMQ_SUB</b> <br/>
</p> <p>A socket of type <i>ZMQ_SUB</i> is used by a <i>subscriber</i> to subscribe to data distributed by a <i>publisher</i>. Initially a <i>ZMQ_SUB</i> socket is not subscribed to any messages, use the <i>ZMQ_SUBSCRIBE</i> option of <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) to specify which messages to subscribe to. The <i>zmq_send()</i> function is not implemented for this socket type.</p>
<p><b>Table 6. Summary of ZMQ_SUB characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_PUB</i>, <i>ZMQ_XPUB</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Receive only</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr>
</table>
 <p><b>ZMQ_XPUB</b> <br/>
</p> <p>Same as ZMQ_PUB except that you can receive subscriptions from the peers in form of incoming messages. Subscription message is a byte 1 (for subscriptions) or byte 0 (for unsubscriptions) followed by the subscription body. Messages without a sub/unsub prefix are also received, but have no effect on subscription status.</p>
<p><b>Table 7. Summary of ZMQ_XPUB characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_SUB</i>, <i>ZMQ_XSUB</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Send messages, receive subscriptions</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Fan out</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Drop</td> </tr>
</table>
 <p><b>ZMQ_XSUB</b> <br/>
</p> <p>Same as ZMQ_SUB except that you subscribe by sending subscription messages to the socket. Subscription message is a byte 1 (for subscriptions) or byte 0 (for unsubscriptions) followed by the subscription body. Messages without a sub/unsub prefix may also be sent, but have no effect on subscription status.</p>
<p><b>Table 8. Summary of ZMQ_XSUB characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_PUB</i>, <i>ZMQ_XPUB</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Receive messages, send subscriptions</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Drop</td> </tr>
</table>
 <h3>Pipeline pattern</h3>
<p>The pipeline pattern is used for distributing data to <i>nodes</i> arranged in a pipeline. Data always flows down the pipeline, and each stage of the pipeline is connected to at least one <i>node</i>. When a pipeline stage is connected to multiple <i>nodes</i> data is round-robined among all connected <i>nodes</i>.</p>
<p>The pipeline pattern is formally defined by <b>http://rfc.zeromq.org/spec:30</b>.</p>
<p><b>ZMQ_PUSH</b> <br/>
</p> <p>A socket of type <i>ZMQ_PUSH</i> is used by a pipeline <i>node</i> to send messages to downstream pipeline <i>nodes</i>. Messages are round-robined to all connected downstream <i>nodes</i>. The <i>zmq_recv()</i> function is not implemented for this socket type.</p>
<p>When a <i>ZMQ_PUSH</i> socket enters the <i>mute</i> state due to having reached the high water mark for all downstream <i>nodes</i>, or, for connection-oriented transports, if the ZMQ_IMMEDIATE option is set and there are no downstream <i>nodes</i> at all, then any <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) operations on the socket shall block until the mute state ends or at least one downstream <i>node</i> becomes available for sending; messages are not discarded.</p>
<p><b>Table 9. Summary of ZMQ_PUSH characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_PULL</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Send only</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Round-robin</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Block</td> </tr>
</table>
 <p><b>ZMQ_PULL</b> <br/>
</p> <p>A socket of type <i>ZMQ_PULL</i> is used by a pipeline <i>node</i> to receive messages from upstream pipeline <i>nodes</i>. Messages are fair-queued from among all connected upstream <i>nodes</i>. The <i>zmq_send()</i> function is not implemented for this socket type.</p>
<p><b>Table 10. Summary of ZMQ_PULL characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_PUSH</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Unidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Receive only</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Block</td> </tr>
</table>

<p>Scatter-gather pattern</p>
 <pre>The scatter-gather pattern is the thread-safe version of the pipeline pattern.
The scatter-gather pattern is used for distributing data to _nodes_ arranged in
a pipeline. Data always flows down the pipeline, and each stage of the pipeline
is connected to at least one _node_. When a pipeline stage is connected to
multiple _nodes_ data is round-robined among all connected _nodes_.
ZMQ_SCATTER
^^^^^^^^
A socket of type 'ZMQ_SCATTER' is used by a scatter-gather _node_ to send messages
to downstream scatter-gather _nodes_. Messages are round-robined to all connected
downstream _nodes_. The _zmq_recv()_ function is not implemented for this
socket type.
When a 'ZMQ_SCATTER' socket enters the 'mute' state due to having reached the
high water mark for all downstream _nodes_, or, for connection-oriented transports,
if the ZMQ_IMMEDIATE option is set and there are no downstream _nodes_ at all,
then any linkzmq:zmq_send[3] operations on the socket shall block until the mute
state ends or at least one downstream _node_ becomes available for sending;
messages are not discarded.
NOTE: 'ZMQ_SCATTER' sockets are threadsafe. They do not accept ZMQ_RCVMORE on receives.
This limits them to single part data.
[horizontal]
.Summary of ZMQ_SCATTER characteristics
Compatible peer sockets:: 'ZMQ_SCATTER'
Direction:: Unidirectional
Send/receive pattern:: Send only
Incoming routing strategy:: N/A
Outgoing routing strategy:: Round-robin
Action in mute state:: Block
ZMQ_GATHER
^^^^^^^^
A socket of type 'ZMQ_GATHER' is used by a scatter-gather _node_ to receive messages
from upstream scatter-gather _nodes_. Messages are fair-queued from among all
connected upstream _nodes_. The _zmq_send()_ function is not implemented for
this socket type.
NOTE: 'ZMQ_GATHER' sockets are threadsafe. They do not accept ZMQ_RCVMORE on receives.
This limits them to single part data.
[horizontal]
.Summary of ZMQ_GATHER characteristics
Compatible peer sockets:: 'ZMQ_GATHER'
Direction:: Unidirectional
Send/receive pattern:: Receive only
Incoming routing strategy:: Fair-queued
Outgoing routing strategy:: N/A
Action in mute state:: Block
Exclusive pair pattern</pre> <p>The exclusive pair pattern is used to connect a peer to precisely one other peer. This pattern is used for inter-thread communication across the inproc transport.</p>
<p>The exclusive pair pattern is formally defined by <b>http://rfc.zeromq.org/spec:31</b>.</p> <p><b>ZMQ_PAIR</b> <br/>
</p> <p>A socket of type <i>ZMQ_PAIR</i> can only be connected to a single peer at any one time. No message routing or filtering is performed on messages sent over a <i>ZMQ_PAIR</i> socket.</p>
<p>When a <i>ZMQ_PAIR</i> socket enters the <i>mute</i> state due to having reached the high water mark for the connected peer, or, for connection-oriented transports, if the ZMQ_IMMEDIATE option is set and there is no connected peer, then any <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) operations on the socket shall block until the peer becomes available for sending; messages are not discarded.</p>
<p>While <i>ZMQ_PAIR</i> sockets can be used over transports other than <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7), their inability to auto-reconnect coupled with the fact new incoming connections will be terminated while any previous connections (including ones in a closing state) exist makes them unsuitable for TCP in most cases.</p>

<p><br/>
<b>Note</b></p><p><i>ZMQ_PAIR</i> sockets are designed for inter-thread communication across the <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7) transport and do not implement functionality such as auto-reconnection.</p>
 <p><b>Table 11. Summary of ZMQ_PAIR characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_PAIR</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Block</td> </tr>
</table>
 <h3>Peer-to-peer pattern</h3>
<p>The peer-to-peer pattern is used to connect a peer to multiple peers. Peer can both connect and bind and mix both of them with the same socket. The peer-to-peer pattern is useful to build peer-to-peer networks (e.g zyre, bitcoin, torrent) where a peer can both accept connections from other peers or connect to them.</p>

<p><br/>
<b>Note</b></p><p>Peer-to-peer is still in draft phase.</p>
 <p><b>ZMQ_PEER</b> <br/>
</p> <p>A <i>ZMQ_PEER</i> socket talks to a set of <i>ZMQ_PEER</i> sockets.</p>
<p>To connect and fetch the <i>routing_id</i> of the peer use <b>zmq_connect_peer</b>(3).</p>
<p>Each received message has a <i>routing_id</i> that is a 32-bit unsigned integer. The application can fetch this with <b>zmq_msg_routing_id</b>(3).</p>
<p>To send a message to a given <i>ZMQ_PEER</i> peer the application must set the peer’s <i>routing_id</i> on the message, using <b>zmq_msg_set_routing_id</b>(3).</p>
<p>If the <i>routing_id</i> is not specified, or does not refer to a connected client peer, the send call will fail with EHOSTUNREACH. If the outgoing buffer for the peer is full, the send call shall block, unless ZMQ_DONTWAIT is used in the send, in which case it shall fail with EAGAIN. The <i>ZMQ_PEER</i> socket shall not drop messages in any case.</p>

<p><br/>
<b>Note</b></p><p><i>ZMQ_PEER</i> sockets are threadsafe. They do not accept the ZMQ_SNDMORE option on sends not ZMQ_RCVMORE on receives. This limits them to single part data.</p>
 <p><b>Table 12. Summary of ZMQ_PEER characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_PEER</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">See text</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Return EAGAIN</td> </tr>
</table>

<p>Channel pattern</p>
 <pre>The channel pattern is the thread-safe version of the exclusive pair pattern.
The channel pattern is used to connect a peer to precisely one other
peer. This pattern is used for inter-thread communication across the inproc
transport.
NOTE: Channel is still in draft phase.
ZMQ_CHANNEL
^^^^^^^^
A socket of type 'ZMQ_CHANNEL' can only be connected to a single peer at any one
time.  No message routing or filtering is performed on messages sent over a
'ZMQ_CHANNEL' socket.
When a 'ZMQ_CHANNEL' socket enters the 'mute' state due to having reached the
high water mark for the connected peer, or, for connection-oriented transports,
if the ZMQ_IMMEDIATE option is set and there is no connected peer, then
any linkzmq:zmq_send[3] operations on the socket shall block until the peer
becomes available for sending; messages are not discarded.
While 'ZMQ_CHANNEL' sockets can be used over transports other than linkzmq:zmq_inproc[7],
their inability to auto-reconnect coupled with the fact new incoming connections will
be terminated while any previous connections (including ones in a closing state)
exist makes them unsuitable for TCP in most cases.
NOTE: 'ZMQ_CHANNEL' sockets are designed for inter-thread communication across
the linkzmq:zmq_inproc[7] transport and do not implement functionality such
as auto-reconnection.
NOTE: 'ZMQ_CHANNEL' sockets are threadsafe. They do not accept ZMQ_RCVMORE on receives.
This limits them to single part data.
[horizontal]
.Summary of ZMQ_CHANNEL characteristics
Compatible peer sockets:: 'ZMQ_CHANNEL'
Direction:: Bidirectional
Send/receive pattern:: Unrestricted
Incoming routing strategy:: N/A
Outgoing routing strategy:: N/A
Action in mute state:: Block
Native Pattern</pre> <p>The native pattern is used for communicating with TCP peers and allows asynchronous requests and replies in either direction.</p> <p><b>ZMQ_STREAM</b> <br/>
</p> <p>A socket of type <i>ZMQ_STREAM</i> is used to send and receive TCP data from a non-0MQ peer, when using the tcp:// transport. A <i>ZMQ_STREAM</i> socket can act as client and/or server, sending and/or receiving TCP data asynchronously.</p>
<p>When receiving TCP data, a <i>ZMQ_STREAM</i> socket shall prepend a message part containing the <i>routing id</i> of the originating peer to the message before passing it to the application. Messages received are fair-queued from among all connected peers.</p>
<p>When sending TCP data, a <i>ZMQ_STREAM</i> socket shall remove the first part of the message and use it to determine the <i>routing id</i> of the peer the message shall be routed to, and unroutable messages shall cause an EHOSTUNREACH or EAGAIN error.</p>
<p>To open a connection to a server, use the zmq_connect call, and then fetch the socket routing id using the zmq_getsockopt call with the ZMQ_ROUTING_ID option.</p>
<p>To close a specific connection, send the routing id frame followed by a zero-length message (see EXAMPLE section).</p>
<p>When a connection is made, a zero-length message will be received by the application. Similarly, when the peer disconnects (or the connection is lost), a zero-length message will be received by the application.</p>
<p>You must send one routing id frame followed by one data frame. The ZMQ_SNDMORE flag is required for routing id frames but is ignored on data frames.</p>
<p><b>Table 13. Summary of ZMQ_STREAM characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;">none.</td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">See text</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">EAGAIN</td> </tr>
</table>
 <h3>Request-reply pattern</h3>
<p>The request-reply pattern is used for sending requests from a ZMQ_REQ <i>client</i> to one or more ZMQ_REP <i>services</i>, and receiving subsequent replies to each request sent.</p>
<p>The request-reply pattern is formally defined by <b>http://rfc.zeromq.org/spec:28</b>.</p>
<p><b>ZMQ_REQ</b> <br/>
</p> <p>A socket of type <i>ZMQ_REQ</i> is used by a <i>client</i> to send requests to and receive replies from a <i>service</i>. This socket type allows only an alternating sequence of <i>zmq_send(request)</i> and subsequent <i>zmq_recv(reply)</i> calls. Each request sent is round-robined among all <i>services</i>, and each reply received is matched with the last issued request.</p>
<p>For connection-oriented transports, If the ZMQ_IMMEDIATE option is set and there is no service available, then any send operation on the socket shall block until at least one <i>service</i> becomes available. The REQ socket shall not discard messages.</p>
<p><b>Table 14. Summary of ZMQ_REQ characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_REP</i>, <i>ZMQ_ROUTER</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Send, Receive, Send, Receive, ...</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Round-robin</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Last peer</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Block</td> </tr>
</table>
 <p><b>ZMQ_REP</b> <br/>
</p> <p>A socket of type <i>ZMQ_REP</i> is used by a <i>service</i> to receive requests from and send replies to a <i>client</i>. This socket type allows only an alternating sequence of <i>zmq_recv(request)</i> and subsequent <i>zmq_send(reply)</i> calls. Each request received is fair-queued from among all <i>clients</i>, and each reply sent is routed to the <i>client</i> that issued the last request. If the original requester does not exist any more the reply is silently discarded.</p>
<p><b>Table 15. Summary of ZMQ_REP characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_REQ</i>, <i>ZMQ_DEALER</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Receive, Send, Receive, Send, ...</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Last peer</td> </tr>
</table>
 <p><b>ZMQ_DEALER</b> <br/>
</p> <p>A socket of type <i>ZMQ_DEALER</i> is an advanced pattern used for extending request/reply sockets. Each message sent is round-robined among all connected peers, and each message received is fair-queued from all connected peers.</p>
<p>When a <i>ZMQ_DEALER</i> socket enters the <i>mute</i> state due to having reached the high water mark for all peers, or, for connection-oriented transports, if the ZMQ_IMMEDIATE option is set and there are no peers at all, then any <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) operations on the socket shall block until the mute state ends or at least one peer becomes available for sending; messages are not discarded.</p>
<p>When a <i>ZMQ_DEALER</i> socket is connected to a <i>ZMQ_REP</i> socket each message sent must consist of an empty message part, the <i>delimiter</i>, followed by one or more <i>body parts</i>.</p>
<p><b>Table 16. Summary of ZMQ_DEALER characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_ROUTER</i>, <i>ZMQ_REP</i>, <i>ZMQ_DEALER</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">Round-robin</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Block</td> </tr>
</table>
 <p><b>ZMQ_ROUTER</b> <br/>
</p> <p>A socket of type <i>ZMQ_ROUTER</i> is an advanced socket type used for extending request/reply sockets. When receiving messages a <i>ZMQ_ROUTER</i> socket shall prepend a message part containing the <i>routing id</i> of the originating peer to the message before passing it to the application. Messages received are fair-queued from among all connected peers. When sending messages a <i>ZMQ_ROUTER</i> socket shall remove the first part of the message and use it to determine the _routing id _ of the peer the message shall be routed to. If the peer does not exist anymore, or has never existed, the message shall be silently discarded. However, if <i>ZMQ_ROUTER_MANDATORY</i> socket option is set to <i>1</i>, the socket shall fail with EHOSTUNREACH in both cases.</p>
<p>When a <i>ZMQ_ROUTER</i> socket enters the <i>mute</i> state due to having reached the high water mark for all peers, then any messages sent to the socket shall be dropped until the mute state ends. Likewise, any messages routed to a peer for which the individual high water mark has been reached shall also be dropped. If, <i>ZMQ_ROUTER_MANDATORY</i> is set to <i>1</i>, the socket shall block or return EAGAIN in both cases.</p>
<p>When a <i>ZMQ_ROUTER</i> socket has <i>ZMQ_ROUTER_MANDATORY</i> flag set to <i>1</i>, the socket shall generate <i>ZMQ_POLLIN</i> events upon reception of messages from one or more peers. Likewise, the socket shall generate <i>ZMQ_POLLOUT</i> events when at least one message can be sent to one or more peers.</p>
<p>When a <i>ZMQ_REQ</i> socket is connected to a <i>ZMQ_ROUTER</i> socket, in addition to the <i>routing id</i> of the originating peer each message received shall contain an empty <i>delimiter</i> message part. Hence, the entire structure of each received message as seen by the application becomes: one or more <i>routing id</i> parts, <i>delimiter</i> part, one or more <i>body parts</i>. When sending replies to a <i>ZMQ_REQ</i> socket the application must include the <i>delimiter</i> part.</p>
<p><b>Table 17. Summary of ZMQ_ROUTER characteristics</b></p>
<table> <tr> <td style="vertical-align: top;">Compatible peer sockets</td> <td style="vertical-align: top;"><i>ZMQ_DEALER</i>, <i>ZMQ_REQ</i>, <i>ZMQ_ROUTER</i></td> </tr> <tr> <td style="vertical-align: top;">Direction</td> <td style="vertical-align: top;">Bidirectional</td> </tr> <tr> <td style="vertical-align: top;">Send/receive pattern</td> <td style="vertical-align: top;">Unrestricted</td> </tr> <tr> <td style="vertical-align: top;">Outgoing routing strategy</td> <td style="vertical-align: top;">See text</td> </tr> <tr> <td style="vertical-align: top;">Incoming routing strategy</td> <td style="vertical-align: top;">Fair-queued</td> </tr> <tr> <td style="vertical-align: top;">Action in mute state</td> <td style="vertical-align: top;">Drop (see text)</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_socket()</i> function shall return an opaque handle to the newly created socket if successful. Otherwise, it shall return NULL and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested socket <i>type</i> is invalid.</p>
<p><b>EFAULT</b></p>
<p>The provided <i>context</i> is invalid.</p>
<p><b>EMFILE</b></p>
<p>The limit on the total number of open 0MQ sockets has been reached.</p>
<p><b>ETERM</b></p>
<p>The context specified was shutdown or terminated.</p> <h2>EXAMPLE</h2>
<p><b>Creating a simple HTTP server using ZMQ_STREAM</b>.</p>
 <pre>void *ctx = zmq_ctx_new ();
assert (ctx);
/* Create ZMQ_STREAM socket */
void *socket = zmq_socket (ctx, ZMQ_STREAM);
assert (socket);
int rc = zmq_bind (socket, &quot;tcp://*:8080&quot;);
assert (rc == 0);
/* Data structure to hold the ZMQ_STREAM routing id */
uint8_t routing_id [256];
size_t routing_id_size = 256;
/* Data structure to hold the ZMQ_STREAM received data */
uint8_t raw [256];
size_t raw_size = 256;
while (1) {
        /*  Get HTTP request; routing id frame and then request */
        routing_id_size = zmq_recv (socket, routing_id, 256, 0);
        assert (routing_id_size &gt; 0);
        do {
                raw_size = zmq_recv (socket, raw, 256, 0);
                assert (raw_size &gt;= 0);
        } while (raw_size == 256);
        /* Prepares the response */
        char http_response [] =
                &quot;HTTP/1.0 200 OK\r\n&quot;
                &quot;Content-Type: text/plain\r\n&quot;
                &quot;\r\n&quot;
                &quot;Hello, World!&quot;;
        /* Sends the routing id frame followed by the response */
        zmq_send (socket, routing_id, routing_id_size, ZMQ_SNDMORE);
        zmq_send (socket, http_response, strlen (http_response), 0);
        /* Closes the connection by sending the routing id frame followed by a zero response */
        zmq_send (socket, routing_id, routing_id_size, ZMQ_SNDMORE);
        zmq_send (socket, 0, 0, 0);
}
zmq_close (socket);
zmq_ctx_destroy (ctx);</pre>  <h2>SEE ALSO</h2>
<p><b>zmq_init</b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
