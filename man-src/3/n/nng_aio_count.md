---
title: "nng_aio_count(3)"
name: "nng_aio_count"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_count/"
description: "nng_aio_count – return number of bytes transferred"
---

<p>nng_aio_count – return number of bytes transferred</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
size_t nng_aio_count(nng_aio *aio);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_count() returns the number of bytes transferred by the asynchronous operation associated with the handle <i>aio</i>.</p>
<p>Some asynchronous operations do not provide meaningful data for this function; for example operations that establish connections do not transfer user data (they may transfer protocol data though) — in this case this function will generally return zero.</p>
<p>This function is most useful when used with operations that make use of of a scatter/gather vector (set by nng_aio_set_iov()).</p>

<p><br/>
<b>Note</b></p><p>The return value from this function is undefined if the operation <br/> has not completed yet. Either call this from the handle’s completion callback, or after waiting for the operation to complete with nng_aio_wait().</p>
 <h2>RETURN VALUES</h2>
<p>The number of bytes transferred by the operation.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_result(3), nng_aio_set_iov(3), nng_aio_wait(3), nng_strerror(3), nng_aio(5), nng(7)</p>
