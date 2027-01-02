---
title: "tlsrpt_get_socket(3)"
name: "tlsrpt_get_socket"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_get_socket/"
description: "tlsrpt_get_socket – returns the socket file descriptor used within a `tlsrpt_connection_t`"
---

<p>tlsrpt_get_socket – returns the socket file descriptor used within a `tlsrpt_connection_t`</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_get_socket(truct tlsrpt_connection_t* con)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_get_socket function returns the socket file descriptor used within a tlsrpt_connection_t. This can be useful to set socket options.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_get_socket function returns the socket file descriptor used within a tlsrpt_connection_t.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
