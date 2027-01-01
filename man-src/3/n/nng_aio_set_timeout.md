---
title: "nng_aio_set_timeout(3)"
name: "nng_aio_set_timeout"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_set_timeout/"
description: "nng_aio_set_timeout – set asynchronous I/O timeout"
---

<p>nng_aio_set_timeout – set asynchronous I/O timeout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef int nng_duration;
void nng_aio_set_timeout(nng_aio *aio, nng_duration timeout);
typedef uint64_t nng_time;
void nng_aio_set_expire(nng_aio *aio, nng_time expiration);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_set_timeout() function sets a <i>timeout</i> for the asynchronous operation associated with <i>aio</i>. This causes a timer to be started when the operation is actually started. If the timer expires before the operation is completed, then it is aborted with an error of NNG_ETIMEDOUT. The <i>timeout</i> is specified as a relative number of milliseconds.</p>
<p>If the timeout is NNG_DURATION_INFINITE, then no timeout is used. If the timeout is NNG_DURATION_DEFAULT, then a &quot;default&quot; or socket-specific timeout is used. (This is frequently the same as NNG_DURATION_INFINITE.)</p>
<p>The nng_aio_set_expire() function is similar to nng_aio_set_timeout(), but sets an absolute expiration time based on the system clock. The <i>expiration</i> is expressed as a number of milliseconds since some point in the past. The nng_clock() function can be used to determine the current value of the clock.</p>

<p><br/>
<b>Tip</b></p><p>As most operations involve some context switching, it is usually a good <br/> idea to allow at least a few tens of milliseconds before timing them out — a too small timeout might not allow the operation to properly begin before giving up!</p>
 <p>The value of <i>timeout</i> set for the <i>aio</i> is persistent, so that if the handle is reused for multiple operations, they will have the same relative timeout.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_cancel(3), nng_aio_result(3), nng_aio(5), nng_duration(5), nng(7)</p>
