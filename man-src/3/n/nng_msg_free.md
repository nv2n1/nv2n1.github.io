---
title: "nng_msg_free(3)"
name: "nng_msg_free"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_free/"
description: "nng_msg_free – free a message"
---

<p>nng_msg_free – free a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_msg_free(nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_free() function deallocates the message <i>msg</i> entirely.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_realloc(3), nng_msg(5), nng(7)</p>
