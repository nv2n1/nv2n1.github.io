---
title: "nng_stream_dialer(5)"
name: "nng_stream_dialer"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_stream_dialer/"
description: "nng_stream_dialer – byte stream dialer"
---

<p>nng_stream_dialer – byte stream dialer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stream_dialer nng_stream_dialer;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_stream_dialer is a handle to a dialer for byte streams, and is responsible for creating nng_stream objects (corresponding to connected byte streams) by connecting to remote peers.</p>

<p><br/>
<b>Note</b></p><p>The nng_stream_dialer object is used for low-level byte stream <br/> connections, and should not be confused with a high-level nng_dialer object.</p>
 <h2>SEE ALSO</h2>
<p>nng_stream_dialer_alloc(3str), nng_stream_dialer_close(3str), nng_stream_dialer_dial(3str), nng_stream_dialer_free(3str), nng_stream(5), nng_stream_listener(5)</p>
