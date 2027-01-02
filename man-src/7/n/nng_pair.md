---
title: "nng_pair(7)"
name: "nng_pair"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_pair/"
description: "nng_pair – pair protocol"
---

<p>nng_pair – pair protocol</p> <h2>SYNOPSIS</h2>
<p>Version 0</p><pre><code>#include &lt;nng/protocol/pair0/pair.h&gt;</code></pre><p>Version 1</p><pre><code>#include &lt;nng/protocol/pair1/pair.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pair</i> protocol implements a peer-to-peer pattern, where relationships between peers are one-to-one.</p> <h3>Socket Operations</h3>
<p>The nng_pair_open() functions create a <i>pair</i> socket.</p>
<p>Normally, this pattern will block when attempting to send a message if no peer is able to receive the message.</p>

<p><br/>
<b>Note</b></p><p>Even though this mode may appear to be reliable, because back-pressure <br/> prevents discarding messages most of the time, there are topologies involving <i>devices</i> (see nng_device()) or raw mode sockets (see NNG_OPT_RAW) where messages may be discarded. Applications that require reliable delivery semantics should consider using <i>req</i> sockets, or implement their own acknowledgment layer on top of <i>pair</i> sockets.</p>
 <h3>Protocol Versions</h3>
<p>Version 0 is the legacy version of this protocol. It lacks any header information, and is suitable when building simple one-to-one topologies.</p>

<p><br/>
<b>Tip</b></p><p>Use version 0 if you need to communicate with other implementations, <br/> including the legacy <i>nanomsg</i> &lt;https://github.com/nanomsg/nanomsg&gt; library or <i>mangos</i> &lt;https://github.com/go-mangos/mangos&gt;.</p>
 <p>Version 1 of the protocol offers improved protection against loops when used with nng_device().</p> <h3>Polyamorous Mode</h3>
<p><br/>
<b>Warning</b></p><p>Polyamorous mode is deprecated, and support for it will likely <br/> be removed in a future release. Applications are strongly discouraged from making further use of it.</p>
 <p>Normally pair sockets are for one-to-one communication, and a given peer will reject new connections if it already has an active connection to another peer.</p>
<p><i>Polyamorous</i> mode changes this, to allow a socket to communicate with multiple directly-connected peers. This mode is enabled by opening a socket with the nng_pair1_open_poly() function</p>

<p><br/>
<b>Note</b></p><p>Polyamorous mode is only available when using pair version 1.</p>
 <p>In polyamorous mode a socket can support many one-to-one connections. In this mode, the application must choose the remote peer to receive an outgoing message by setting the nng_pipe to use for the outgoing message with the nng_msg_set_pipe() function.</p>
<p>If no remote peer is specified by the sender, then the protocol will select any available connected peer.</p>
<p>Most often the value of the outgoing pipe will be obtained from an incoming message using the nng_msg_get_pipe() function, such as when replying to an incoming message.</p>

<p><br/>
<b>Note</b></p><p>Directed send <i>only</i> works with directly connected peers. <br/> It will not function across device proxies.</p>
 <p>In order to prevent head-of-line blocking, if the peer on the given pipe is not able to receive (or the pipe is no longer available, such as if the peer has disconnected), then the message will be discarded with no notification to the sender.</p> <h3>Protocol Options</h3>
<p>The following protocol-specific options are available.</p>
<p>NNG_OPT_MAXTTL</p>
<p>(int, version 1 only). Maximum time-to-live.</p>
<p>NNG_OPT_PAIR1_POLY</p>
<p>(bool, version 1 only) This option is no longer supported. Formerly it was used to configure <i>polyamorous</i> mode, but that mode is now established by using the nng_pair1_open_poly() function.</p> <h3>Protocol Headers</h3>
<p>Version 0 of the pair protocol has no protocol-specific headers.</p>
<p>Version 1 of the pair protocol uses a single 32-bit unsigned value. The low-order (big-endian) byte of this value contains a &quot;hop&quot; count, and is used in conjunction with the NNG_OPT_MAXTTL option to guard against device forwarding loops. This value is initialized to 1, and incremented each time the message is received by a new node.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_pair_open/">nng_pair_open</a>(3), nng_options(5), nng(7)</p>
