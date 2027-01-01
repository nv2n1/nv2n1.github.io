---
title: "nng_msg_header_append(3)"
name: "nng_msg_header_append"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_header_append/"
description: "nng_msg_header_append – append to message header"
---

<p>nng_msg_header_append – append to message header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_header_append(nng_msg *msg, const void *val, size_t size);
int nng_msg_header_append_u16(nng_msg *msg, uint16_t val16);
int nng_msg_header_append_u32(nng_msg *msg, uint32_t val32);
int nng_msg_header_append_u64(nng_msg *msg, uint64_t val64);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_header_append() family of functions appends data to the end of the headers of message <i>msg</i>, reallocating it if necessary. The first function appends <i>size</i> bytes, copying them from <i>val</i>.</p>
<p>The remaining functions append the value (such as <i>val32</i>) in network-byte order (big-endian).</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_header(3), nng_msg_header_chop(3), nng_msg_header_insert(3), nng_msg_header_len(3), nng_msg_header_trim(3), nng_msg_free(3), nng_strerror(3), nng(7)</p>
