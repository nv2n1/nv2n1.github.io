---
title: "nng_aio(5)"
name: "nng_aio"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_aio/"
description: "nng_aio – asynchronous I/O handle"
---

<p>nng_aio – asynchronous I/O handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_aio nng_aio;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_aio is an opaque structure used in conjunction with asynchronous I/O operations. Every asynchronous operation uses one of these structures, each of which can only be used with a single operation at a time.</p>
<p>Asynchronous operations are performed without blocking calling application threads. Instead the application registers a callback function to be executed when the operation is complete (whether successfully or not). This callback will be executed exactly once.</p>
<p>The asynchronous I/O framework also supports cancellation of operations that are already in progress (see nng_aio_cancel()), as well setting a maximum timeout for them to complete within (see nng_aio_set_timeout()).</p>
<p>It is also possible to initiate an asynchronous operation, and wait for it to complete using nng_aio_wait().</p>
<p>These structures are created using the nng_aio_alloc(), and destroyed using nng_aio_free().</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_aio_abort/">nng_aio_abort</a>(3), <a href="/docs/linux/man/3-nng_aio_alloc/">nng_aio_alloc</a>(3), <a href="/docs/linux/man/3-nng_aio_cancel/">nng_aio_cancel</a>(3), <a href="/docs/linux/man/3-nng_aio_count/">nng_aio_count</a>(3), <a href="/docs/linux/man/3-nng_aio_free/">nng_aio_free</a>(3), <a href="/docs/linux/man/3-nng_aio_get_input/">nng_aio_get_input</a>(3), <a href="/docs/linux/man/3-nng_aio_get_msg/">nng_aio_get_msg</a>(3), <a href="/docs/linux/man/3-nng_aio_get_output/">nng_aio_get_output</a>(3), <a href="/docs/linux/man/3-nng_aio_result/">nng_aio_result</a>(3), <a href="/docs/linux/man/3-nng_aio_set_input/">nng_aio_set_input</a>(3), <a href="/docs/linux/man/3-nng_aio_set_iov/">nng_aio_set_iov</a>(3), <a href="/docs/linux/man/3-nng_aio_set_msg/">nng_aio_set_msg</a>(3), <a href="/docs/linux/man/3-nng_aio_set_timeout/">nng_aio_set_timeout</a>(3), <a href="/docs/linux/man/3-nng_aio_stop/">nng_aio_stop</a>(3), <a href="/docs/linux/man/3-nng_aio_wait/">nng_aio_wait</a>(3), <a href="/docs/linux/man/3-nng_strerror/">nng_strerror</a>(3), nng_aio(5), nng(7)</p>
