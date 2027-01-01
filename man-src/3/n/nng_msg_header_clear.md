---
title: "nng_msg_header_clear(3)"
name: "nng_msg_header_clear"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_header_clear/"
description: "nng_msg_header_clear – clear message header"
---

<p>nng_msg_header_clear – clear message header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_msg_header_clear(nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_clear() function resets the header length of <i>msg</i> to zero.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_free(3), nng(7)</p>
