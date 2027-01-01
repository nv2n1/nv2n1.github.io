---
title: "nng_msg_header(3)"
name: "nng_msg_header"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_header/"
description: "nng_msg_header – return message header"
---

<p>nng_msg_header – return message header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void *nng_msg_header(nng_msg *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_header() function returns a pointer to the start of the header content of the message <i>msg</i>.</p>

<p><br/>
<b>Note</b></p><p>The message header contains protocol-specific header content. Most <br/> applications should not need to access this content, but it is available for raw mode sockets (set with the NNG_OPT_RAW option.)</p>
 
<p><br/>
<b>Note</b></p><p>The value returned by this is invalidated by a call to any of the <br/> functions that modify the message or the header content.</p>
 <h2>RETURN VALUES</h2>
<p>Pointer to start of message header.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_body(3), nng_msg_free(3), nng_msg_header_append(3), nng_msg_header_chop(3), nng_msg_header_insert(3) nng_msg_header_len(3), nng_msg_header_trim(3), nng_msg(5), nng(7)</p>
