---
title: "nng_msg_realloc(3)"
name: "nng_msg_realloc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_realloc/"
description: "nng_msg_realloc – reallocate a message"
---

<p>nng_msg_realloc – reallocate a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_realloc(nng_msg *msg, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_realloc() function re-allocates a message so that it has a body of length <i>size</i>. This message attempts to avoid extra allocations, and will reuse the existing memory when possible.</p>

<p><br/>
<b>Tip</b></p><p>nng_msg_realloc is suitable for creating space for direct writing of data. <br/> When appending many small pieces of data to a message using nng_msg_append(), allocations may be reduced by first using nng_msg_reserve() to create sufficient space. In any case, reallocating or appending to a message is guaranteed to succeed if the resulting body length is less than nng_msg_capacity().</p>
 
<p><br/>
<b>Note</b></p><p>Pointers to message body and header content obtained prior to this <br/> function must not be in use, as the underlying memory used for the message may have changed, particularly if the message size is increasing.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists to reallocate a message.</p> <h2>SEE ALSO</h2>
<p>nng_msg_reserve(3), nng_msg_alloc(3), nng_msg_append(3), nng_msg_body(3), nng_msg_chop(3), nng_msg_free(3), nng_msg_insert(3), nng_msg_len(3), nng_msg_trim(3), nng_strerror(3), nng_msg(5), nng(7)</p>
