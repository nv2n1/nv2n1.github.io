---
title: "nng_msg_dup(3)"
name: "nng_msg_dup"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_msg_dup/"
description: "nng_msg_dup – duplicate a message"
---

<p>nng_msg_dup – duplicate a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_msg_dup(nng_msg **dup, nng_msg_t *orig);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_msg_dup() makes a duplicate of the original message <i>orig</i>, and saves the result in the location pointed by <i>dup</i>. The actual message body and header content is copied, but the duplicate may contain a different amount of unused space than the original message.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists to duplicate a message.</p> <h2>SEE ALSO</h2>
<p>nng_msg_alloc(3), nng_msg_free(3), nng_strerror(3), nng_msg(5), nng(7)</p>
