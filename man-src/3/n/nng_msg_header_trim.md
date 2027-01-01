---
title: "nng_msg_header_trim(3)"
name: "nng_msg_header_trim"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_header_trim/"
description: "nng_msg_header_trim – remove data from start of message header"
---

<p>nng_msg_header_trim – remove data from start of message header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_header_trim(nng_msg *msg, size_t size);
int nng_msg_header_trim_u16(nng_msg *msg, uint16_t *val16);
int nng_msg_header_trim_u32(nng_msg *msg, uint32_t *val32);
int nng_msg_header_trim_u64(nng_msg *msg, uint64_t *val64);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_header_trim() family of functions remove data from the start of the header of message <i>msg</i>. The first function removes <i>size</i> bytes. The remaining functions removes 2, 4, or 8 bytes, and stores them in the value (such as <i>val32</i>), after converting them from network-byte order (big-endian) to native byte order.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EINVAL</p>
<p>The message header is too short to remove the requested data.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_header(3), nng_msg_header_append(3), nng_msg_header_chop(3), nng_msg_header_insert(3), nng_msg_header_len(3), nng_msg_free(3), nng_strerror(3), nng_msg(5), nng(7)</p>
