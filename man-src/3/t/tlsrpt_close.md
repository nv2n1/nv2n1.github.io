---
title: "tlsrpt_close(3)"
name: "tlsrpt_close"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_close/"
description: "tlsrpt_close – `tlsrpt_close` closes the tlsrpt_connetion_t object"
---

<p>tlsrpt_close – `tlsrpt_close` closes the tlsrpt_connetion_t object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_close(struct tlsrpt_connection_t** pcon)</code></pre><h2>DESCRIPTION</h2>
<p>The function tlsrpt_close closes the tlsrpt_connetion_t object. tlsrpt_close closes the socket, resets the destination socket address to all zero bytes, deallocates the struct tlsrpt_connection_t and sets *pcon to NULL.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_close function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_open[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
