---
title: "nng_msg_chop(3)"
name: "nng_msg_chop"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_chop/"
description: "nng_msg_chop – remove data from end of message body"
---

<p>nng_msg_chop – remove data from end of message body</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_chop(nng_msg *msg, size_t size);
int nng_msg_chop_u16(nng_msg *msg, uint16_t *val16);
int nng_msg_chop_u32(nng_msg *msg, uint32_t *val32);
int nng_msg_chop_u64(nng_msg *msg, uint64_t *val64);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_chop() family of functions removes data from the end of the body of message <i>msg</i>. The first function removes <i>size</i> bytes. The remaining functions remove 2, 4, or 8 bytes, and stores them in the value (such as <i>val32</i>), after converting them from network-byte order (big-endian) to native byte order.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EINVAL</p>
<p>The message body is too short to remove the requested data.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_append(3), nng_msg_body(3), nng_msg_free(3), nng_msg_insert(3), nng_msg_len(3), nng_msg_capacity(3), nng_msg_reserve(3), nng_msg_realloc(3), nng_msg_trim(3), nng_strerror(3), nng_msg(5), nng(7)</p>
