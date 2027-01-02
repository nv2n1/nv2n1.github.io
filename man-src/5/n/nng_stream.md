---
title: "nng_stream(5)"
name: "nng_stream"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_stream/"
description: "nng_stream – byte stream"
---

<p>nng_stream – byte stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stream nng_stream;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_stream represents a byte stream. This may correspond to an underlying connection such a TCP connection or a connected UNIX domain socket or named pipe.</p>

<p><br/>
<b>Note</b></p><p>The nng_stream object is used for raw byte stream connections, and <br/> should not be confused with a pipe object created on socket using the nng_listen(), nng_dial() or related functions.</p>
 <p>These objects are created either establishing an outgoing connection with nng_stream_dialer_dial() or by accepting in incoming connection with nng_stream_listener_accept().</p>
<p>Byte streams are reliable in that data will not be delivered out of order, or with portions missing.</p>
<p>Data can be sent using nng_stream_send() or received with nng_stream_recv().</p>
<p>When the connection is no longer needed, it should be freed with nng_stream_free().</p>

<p><br/>
<b>Tip</b></p><p>It is possible to close the connection, without freeing it, by <br/> using nng_stream_close().</p>
 <p>Byte streams may, depending on the underlying technology, support various options, which can be accessed using the nng_stream_get() and nng_stream_set() family of functions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libnng/">libnng</a>(3), nng_stream_close(3str), nng_stream_dialer_dial(3str), nng_stream_free(3str), nng_stream_get(3str), nng_stream_listener_accept(3str), nng_stream_recv(3str), nng_stream_send(3str), nng_stream_set(3str), nng_options(5), nng(7),</p>
