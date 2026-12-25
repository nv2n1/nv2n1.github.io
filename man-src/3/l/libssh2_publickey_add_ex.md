---

title: "libssh2_publickey_add_ex(3)"
name: "libssh2_publickey_add_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_publickey_add_ex/"
description: "libssh2_publickey_add_ex – Add a public key entry"
---

<p>libssh2_publickey_add_ex – Add a public key entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_publickey_add_ex(LIBSSH2_PUBLICKEY *pkey,
                         const unsigned char *name, unsigned long name_len,
                         const unsigned char *blob, unsigned long blob_len,
                         char overwrite, unsigned long num_attrs,
                         const libssh2_publickey_attribute attrs[])</code></pre><h2>DESCRIPTION</h2>
<p>TBD</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, negative on failure.</p> <h2>ERRORS</h2>
<p>LIBSSH2_ERROR_BAD_USE LIBSSH2_ERROR_ALLOC, LIBSSH2_ERROR_EAGAIN LIBSSH2_ERROR_SOCKET_SEND, LIBSSH2_ERROR_SOCKET_TIMEOUT, LIBSSH2_ERROR_PUBLICKEY_PROTOCOL,</p>
