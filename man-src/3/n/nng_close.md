---
title: "nng_close(3)"
name: "nng_close"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_close/"
description: "nng_close – close socket"
---

<p>nng_close – close socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_close(nng_socket s);
int nng_socket_close(nng_socket s);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_socket_close() function closes the supplied socket, <i>s</i>. Messages that have been submitted for sending may be flushed or delivered, depending upon the transport.</p>
<p>The nng_close() function also does this, and is the old name for this function. The nng_close() function is considered deprecated and may be removed in the next major release.</p>
<p>Further attempts to use the socket after this call returns will result in NNG_ECLOSED. Threads waiting for operations on the socket when this call is executed may also return with an NNG_ECLOSED result.</p>

<p><br/>
<b>Note</b></p><p>Closing the socket while data is in transmission will likely lead to loss <br/> of that data. There is no automatic linger or flush to ensure that the socket send buffers have completely transmitted. It is recommended to wait a brief period after calling nng_send() or similar functions, before calling this function.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>The socket <i>s</i> is already closed or was never opened.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_options(5), nng_socket(5), nng(7)</p>
