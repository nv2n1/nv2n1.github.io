---
title: "nng_aio_alloc(3)"
name: "nng_aio_alloc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_alloc/"
description: "nng_aio_alloc – allocate asynchronous I/O handle"
---

<p>nng_aio_alloc – allocate asynchronous I/O handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_aio_alloc(nng_aio **aiop, void (*callb)(void *), void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_alloc() function allocates a handle for asynchronous I/O operations, and stores a pointer to it in <i>aiop</i>. The handle is initialized with a completion callback of <i>callb</i>, which will be executed when an associated asynchronous operation finishes. It will be called with the argument <i>arg</i>.</p>

<p><br/>
<b>Note</b></p><p>The callback <i>callb</i> must not perform any blocking operations, and <br/> must complete its execution quickly. If <i>callb</i> does block, this can lead ultimately to an apparent &quot;hang&quot; or deadlock in the application. This also means you should avoid operations such as allocating new objects, which also means opening or closing sockets, dialers, and so forth.</p>
 
<p><br/>
<b>Tip</b></p><p>If more complex or blocking work needs to be performed by <i>callb</i>, a separate <br/> thread can be used, along with a condition variable which can be signaled by the callback.</p>
 <p>Asynchronous I/O operations all take an nng_aio handle such as allocated by this function. Such operations are usually started by a function that returns immediately. The operation is then run asynchronously, and completes sometime later. When that operation is complete, the callback supplied here is called, and that callback is able to determine the result of the operation using nng_aio_result(), nng_aio_count(), and nng_aio_get_output().</p>
<p>It is possible to wait synchronously for an otherwise asynchronous operation by using the function nng_aio_wait(). In that case, it is permissible for <i>callb</i> and <i>arg</i> to both be NULL. Note that if these are NULL, then it will not be possible to determine when the operation is complete except by calling the aforementioned nng_aio_wait().</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory to perform the operation.</p> <h2>SEE ALSO</h2>
<p>nng_aio_abort(3), nng_aio_cancel(3), nng_aio_count(3), nng_aio_free(3), nng_aio_get_input(3), nng_aio_get_msg(3), nng_aio_get_output(3), nng_aio_result(3), nng_aio_set_input(3), nng_aio_set_iov(3), nng_aio_set_msg(3), nng_aio_set_timeout(3), nng_aio_stop(3), nng_aio_wait(3), nng_strerror(3), nng_aio(5), nng(7)</p>
