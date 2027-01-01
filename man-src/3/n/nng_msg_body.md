---
title: "nng_msg_body(3)"
name: "nng_msg_body"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_body/"
description: "nng_msg_body – return message body"
---

<p>nng_msg_body – return message body</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void *nng_msg_body(nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_body() function returns a pointer to the start of the body content of the message <i>msg</i>.</p>

<p><br/>
<b>Note</b></p><p>The value returned by this is invalidated by a call to any of the <br/> functions that modify the message itself. Such functions are nng_msg_free(), nng_msg_realloc(), any of the nng_msg_trim(), nng_msg_chop(), nng_msg_append(), or nng_msg_insert() variants.</p>
 <h2>RETURN VALUES</h2>
<p>Pointer to start of message body.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_append(3), nng_msg_chop(3), nng_msg_free(3), nng_msg_insert(3), nng_msg_len(3), nng_msg_capacity(3), nng_msg_reserve(3), nng_msg_realloc(3), nng_msg_trim(3), nng_msg(5), nng(7)</p>
