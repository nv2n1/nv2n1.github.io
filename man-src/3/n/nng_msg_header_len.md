---
title: "nng_msg_header_len(3)"
name: "nng_msg_header_len"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_header_len/"
description: "nng_msg_header_len – return message header length"
---

<p>nng_msg_header_len – return message header length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
size_t nng_msg_header_len(nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_header_len() returns the length of message header of <i>msg</i>.</p> <h2>RETURN VALUES</h2>
<p>Length of message header.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_header(3), nng_msg(5), nng(7)</p>
