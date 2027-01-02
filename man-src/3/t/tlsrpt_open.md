---
title: "tlsrpt_open(3)"
name: "tlsrpt_open"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_open/"
description: "tlsrpt_open – `tlsrpt_open` allocates and initializes the `struct tlsrpt_connection_t` object"
---

<p>tlsrpt_open – `tlsrpt_open` allocates and initializes the `struct tlsrpt_connection_t` object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_open(struct tlsrpt_connection_t** pcon, const char* socketname)</code></pre><h2>DESCRIPTION</h2>
<p>The function tlsrpt_open allocates and initializes the struct tlsrpt_connection_t object. This function creates the socket and initializes the destination socket address of the TLSRPT collectd. There is no actual connection internally, the socket is a connection-less datagram socket.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_open function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_close[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
