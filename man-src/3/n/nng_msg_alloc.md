---
title: "nng_msg_alloc(3)"
name: "nng_msg_alloc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_alloc/"
description: "nng_msg_alloc – allocate a message"
---

<p>nng_msg_alloc – allocate a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_alloc(nng_msg **msgp, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_alloc() function allocates a new message with body length <i>size</i> and stores the result in <i>msgp</i>. Messages allocated with this function contain a body and optionally a header. They are used with receive and transmit functions.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists to allocate a message.</p> <h2>SEE ALSO</h2>
<p>nng_msg_free(3), nng_msg_body(3), nng_msg_dup(3), nng_msg_header(3), nng_msg_header_len(3), nng_msg_len(3), nng_msg_capacity(3), nng_msg_reserve(3), nng_msg_realloc(3), nng_strerror(3), nng_msg(5), nng(7)</p>
