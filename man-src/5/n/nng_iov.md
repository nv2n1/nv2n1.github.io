---
title: "nng_iov(5)"
name: "nng_iov"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_iov/"
description: "nng_iov – scatter/gather element"
---

<p>nng_iov – scatter/gather element</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct {
    void * iov_buf;
    size_t iov_len;
} nng_iov;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_iov structure represents a single element in a scatter/gather array. Some operations can use arrays of these to access different regions of memory in a single operation. For example, it may be useful to send a message with header data from one part of memory, and a user payload from another.</p>
<p>The operations that do this typically store an array of these in an nng_aio structure using the nng_aio_set_iov() function.</p>
<p>The following structure members are present:</p>
<p>iov_buf</p>
<p>This is a pointer to the first byte within the memory being referenced by this scatter/gather element.</p>
<p>iov_len</p>
<p>This is the size in bytes of this scatter/gather element.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_aio_set_iov/">nng_aio_set_iov</a>(3), nng_aio(5), nng(7)</p>
