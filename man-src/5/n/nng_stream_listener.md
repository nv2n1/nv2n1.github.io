---
title: "nng_stream_listener(5)"
name: "nng_stream_listener"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_stream_listener/"
description: "nng_stream_listener – byte stream listener"
---

<p>nng_stream_listener – byte stream listener</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stream_listener nng_stream_listener;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_stream_listener is a handle to a byte stream listener, which is responsible for accepting incoming connections and creating corresponding nng_stream from them.</p>

<p><br/>
<b>Note</b></p><p>The nng_stream_listener object is a low-level object for <br/> raw byte stream connections, and should not be confused with a high-level nng_listener object.</p>
 <h2>SEE ALSO</h2>
<p>nng_stream_listener_accept(3str), nng_stream_listener_alloc(3str), nng_stream_listener_close(3str), nng_stream_listener_free(3str), nng_stream_listener_listen(3str), nng_stream(5), nng_stream_dialer(5)</p>
