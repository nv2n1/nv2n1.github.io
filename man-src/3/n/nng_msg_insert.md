---
title: "nng_msg_insert(3)"
name: "nng_msg_insert"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_insert/"
description: "nng_msg_insert – prepend to message body"
---

<p>nng_msg_insert – prepend to message body</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_insert(nng_msg *msg, const void *val, size_t size);
int nng_msg_insert_u16(nng_msg *msg, uint16_t val16);
int nng_msg_insert_u32(nng_msg *msg, uint32_t val32);
int nng_msg_insert_u64(nng_msg *msg, uint64_t val64);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_insert() family of functions prepends data to the front of the body of message <i>msg</i>, reallocating it if necessary. The first function prepends <i>size</i> bytes, copying them from <i>val</i>. The remaining functions prepend the specified value (such as <i>val32</i>) in network-byte order (big-endian).</p>

<p><br/>
<b>Tip</b></p><p>These functions make use of space pre-allocated in front of the <br/> message body if available, so they can often avoid performing any reallocation. Applications should use these instead of reallocating and copying message content themselves, in order to benefit from this capability.</p>
 <h2>RETURN VALUES</h2>
<p>These functions return 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_append(3), nng_msg_body(3), nng_msg_chop(3), nng_msg_free(3), nng_msg_len(3), nng_msg_realloc(3), nng_msg_trim(3), nng_strerror(3), nng_msg(5), nng(7)</p>
