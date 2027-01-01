---
title: "nng_sleep_aio(3)"
name: "nng_sleep_aio"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_sleep_aio/"
description: "nng_sleep_aio – sleep asynchronously"
---

<p>nng_sleep_aio – sleep asynchronously</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_sleep_aio(nng_duration msec, nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_sleep_aio() function provides an asynchronous delay mechanism, causing the callback for <i>aio</i> to be executed after <i>msec</i> milliseconds. If the sleep finishes completely, the result will always be zero.</p>

<p><br/>
<b>Note</b></p><p>If a timeout is set on <i>aio</i> using <br/> nng_aio_set_timeout(), and it is shorter than <i>msec</i>, then the sleep will wake up early, with a result code of NNG_ETIMEDOUT.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_abort(3), nng_aio_alloc(3), nng_aio_set_timeout(3), nng_strerror(3), nng_aio(5), nng_duration(5), nng(7)</p>
