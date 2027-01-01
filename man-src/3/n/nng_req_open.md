---
title: "nng_req_open(3)"
name: "nng_req_open"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_req_open/"
description: "nng_req_open – create req socket"
---

<p>nng_req_open – create req socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/protocol/reqrep0/req.h&gt;
int nng_req0_open(nng_socket *s);
int nng_req0_open_raw(nng_socket *s);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_req0_open() function creates a <i>req</i> version 0 socket and returns it at the location pointed to by <i>s</i>.</p>
<p>The nng_req0_open_raw() function creates a <i>req</i> version 0 socket in raw mode and returns it at the location pointed to by <i>s</i>.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol is not supported.</p> <h2>SEE ALSO</h2>
<p>nng_options(5), nng_socket(5), nng_rep(7), nng_req(7), nng(7)</p>
