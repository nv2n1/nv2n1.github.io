---
title: "Message::Passing::ZeroMQ::Role::HasASocket(3)"
name: "message-passing-zeromq-role-hasasocket"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-zeromq-role-hasasocket/"
description: "Message::Passing::ZeroMQ::Role::HasASocket – Role for instances which have a ZeroMQ socket."
---

<p>Message::Passing::ZeroMQ::Role::HasASocket – Role for instances which have a ZeroMQ socket.</p> <h2>ATTRIBUTES</h2> <h3>socket_bind</h3>
<p>Bind a server to an address.</p>
<p>For example &quot;tcp://*:5222&quot; to make a server listening on a port on all of the host's addresses, or &quot;tcp://127.0.0.1:5222&quot; to bind the socket to a specific IP on the host.</p> <h3>connect</h3>
<p>Connect to a server. For example &quot;tcp://127.0.0.1:5222&quot;.</p>
<p>This option is mutually exclusive with socket_bind, as sockets can connect in one direction only.</p> <h3>socket_type</h3>
<p>The connection direction can be either the same as, or the opposite of the message flow direction.</p>
<p>The currently supported socket types are:</p>
<p><i>PUB</i></p>
<p>This socket publishes messages to zero or more subscribers.</p>
<p>All subscribers get a copy of each message.</p>
<p><i>SUB</i></p>
<p>The pair of PUB, receives broadcast messages.</p>
<p><i>PUSH</i></p>
<p>This socket type distributes messages in a round-robin fashion between subscribers. Therefore N subscribers will see 1/N of the message flow.</p> <h3>PULL</h3>
<p>The pair of PUSH, receives a proportion of messages distributed.</p> <h3>linger</h3>
<p>Integer indicating the value of the ZMQ_LINGER options.</p>
<p>Defaults to 0 meaning sockets will not block on shutdown if a server is unavailable (i.e. queued messages will be discarded).</p>
<p><i>socket_hwm</i></p>
<p>Set the High Water Mark for the socket. Depending on the socket type, messages are likely to be discarded once this high water mark is exceeded (i.e. there are more than this many messages buffered).</p>
<p>A value of 0 disables the high water mark, meaning that messages will be buffered until RAM runs out.</p>
<p><i>socket_builder</i></p>
<p>A code reference returning a new ZeroMQ::Socket instance within a new ZeroMQ::Context every time it is called.</p>
<p>If a value this attribute is provided, responsibility for building sockets is solely the callback's responsibility. None of the other attributes usually involved in creating sockets, such as &quot;socket_type&quot;, &quot;linger&quot;, or &quot;socket_hmw&quot; will be taken into account automatically.</p>
<p>If a socket builder callback needs to make use of the aforementioned attributes, it will have to do so manually by looking at the object implementing &quot;Message::Passing::ZeroMQ::Role::HasASocket&quot;, which is going to be passed to the callback as the first argument upon invocation.</p>
<p>The second and final argument passed to the callback with be a newly ZeroMQ::Context that the new socket is expected to be created in.</p> <h2>METHODS</h2> <h3>setsockopt</h3>
<p>For wrapping by sub-classes to set options after the socket is created.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing::ZeroMQ.</p>
