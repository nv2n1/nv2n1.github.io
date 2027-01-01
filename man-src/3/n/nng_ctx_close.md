---
title: "nng_ctx_close(3)"
name: "nng_ctx_close"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_ctx_close/"
description: "nng_ctx_close – close context"
---

<p>nng_ctx_close – close context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_ctx_close(nng_ctx ctx);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_ctx_close() function closes the context <i>ctx</i>. Messages that have been submitted for sending may be flushed or delivered, depending upon the transport.</p>
<p>Further attempts to use the context after this call returns will result in NNG_ECLOSED. Threads waiting for operations on the context when this call is executed may also return with an NNG_ECLOSED result.</p>

<p><br/>
<b>Note</b></p><p>Closing the socket associated with <i>ctx</i> <br/> (using nng_close()) also closes this context.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>The context <i>ctx</i> is already closed or was never opened.</p> <h2>SEE ALSO</h2>
<p>nng_ctx_open(3), nng_strerror(3), nng_ctx(5), nng(7)</p>
