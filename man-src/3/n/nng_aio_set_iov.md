---
title: "nng_aio_set_iov(3)"
name: "nng_aio_set_iov"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_aio_set_iov/"
description: "nng_aio_set_iov – set scatter/gather vector"
---

<p>nng_aio_set_iov – set scatter/gather vector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_aio_set_iov(nng_aio *aio, unsigned int niov, nng_iov *iov);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_aio_set_iov() function sets a scatter/gather vector <i>iov</i> on the handle <i>aio</i>.</p>
<p>The <i>iov</i> is a pointer to an array of <i>niov</i> nng_iov structures, which have the following definition:</p>
 <pre>    typedef struct nng_iov {
        void * iov_buf;
        size_t iov_len;
    };</pre> <p>The <i>iov</i> is copied into storage in the <i>aio</i> itself, so that callers may use stack allocated nng_iov structures. The values pointed to by the iov_buf members are <b>not</b> copied by this function though.</p>
<p>A maximum of four (4) nng_iov members may be supplied.</p>

<p><br/>
<b>Note</b></p><p>Earlier versions of the library could accept longer scatter-gather lists. <br/> However, no known consumers have ever needed a scatter-gather list longer than 4 vectors. As a result, the implementation limit was reduced, and heap allocations which could fail were removed.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EINVAL</p>
<p>Value of specified <i>niov</i> is too large.</p> <h2>SEE ALSO</h2>
<p>nng_aio_alloc(3), nng_aio_cancel(3), nng_aio_count(3), nng_aio_result(3), nng_aio(5), nng_iov(5), nng(7)</p>
