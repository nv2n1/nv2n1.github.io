---
title: "nng_str_sockaddr(3)"
name: "nng_str_sockaddr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_str_sockaddr/"
description: "nng_str_sockaddr – get string representation of socket address"
---

<p>nng_str_sockaddr – get string representation of socket address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#define NNG_MAXADDRSTRLEN (NNG_MAXADDRLEN+16)
const char *nng_str_sockaddr(const nng_sockaddr *sa, char *buf, size_t bufsz)</code></pre><h2>DESCRIPTION</h2>
<p>The nng_str_sockaddr() is used to provide a displayable representation for the socket address <i>sa</i>. The content will be stored the location provided by <i>buf</i>, and will be formatted to fit within <i>bufsz</i> bytes, truncating if necessary.</p>
<p>As long as <i>bufsz</i> is greater than zero, the result will be properly zero-terminated in the usual fashion.</p>
<p>The NNG_MAXADDRSTRLEN can be used to provide a buffer large enough to hold most socket addresses. It is possible for applications to use very much larger socket addresses (using very long paths for IPC or inproc), but such addresses are not generally compatible with other implementations, and will be truncated here.</p> <h2>RETURN VALUES</h2>
<p>This function returns the <i>buf</i> argument.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_sockaddr(5)</p>
