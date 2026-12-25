---

title: "libssh2_base64_decode(3)"
name: "libssh2_base64_decode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_base64_decode/"
description: "libssh2_base64_decode – decode a base64 encoded string"
---

<p>libssh2_base64_decode – decode a base64 encoded string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_base64_decode(LIBSSH2_SESSION *session, char **dest,
                      unsigned int *dest_len, const char *src,
                      unsigned int src_len);</code></pre><h2>DESCRIPTION</h2>
<p>This function is deemed DEPRECATED and will be removed from libssh2 in a future version. Do not use it!</p>
<p>Decode a base64 chunk and store it into a newly allocated buffer. 'dest_len' will be set to hold the length of the returned buffer that '*dest' will point to.</p>
<p>The returned buffer is allocated by this function, but it is not clear how to free that memory!</p> <h2>BUGS</h2>
<p>The memory that *dest points to is allocated by the malloc function libssh2 uses, but there is no way for an application to free this data in a safe and reliable way!</p> <h2>RETURN VALUE</h2>
<p>0 if successful, -1 if any error occurred.</p>
