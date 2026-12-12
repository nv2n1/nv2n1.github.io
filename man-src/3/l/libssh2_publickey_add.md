---

title: "libssh2_publickey_add(3)"
name: "libssh2_publickey_add"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_publickey_add/"
description: "libssh2_publickey_add – convenience macro for libssh2_publickey_add_ex(3) calls"
---

<p> libssh2_publickey_add &#8211; convenience macro for <i><a href="/docs/linux/man/3-libssh2_publickey_add_ex/">libssh2_publickey_add_ex</a>(3)</i> calls</p>
<h2>SYNOPSIS</h2>
<p> #include &lt;libssh2.h&gt; </p>
<p> int libssh2_publickey_add(LIBSSH2_PUBLICKEY *pkey, <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> const unsigned char *name,</p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;const unsigned char&nbsp;*blob, unsigned long blob_len, char overwrite,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unsigned long num_attrs, const libssh2_publickey_attribute attrs[]); </p>
<h2>DESCRIPTION</h2>
<p> This is a macro defined in a public libssh2 header file that is using the underlying function <i><a href="/docs/linux/man/3-libssh2_publickey_add_ex/">libssh2_publickey_add_ex</a>(3)</i>.</p>
<h2>RETURN VALUE</h2>
<p> See <i><a href="/docs/linux/man/3-libssh2_publickey_add_ex/">libssh2_publickey_add_ex</a>(3)</i></p>
<h2>ERRORS</h2>
<p> See <i><a href="/docs/linux/man/3-libssh2_publickey_add_ex/">libssh2_publickey_add_ex</a>(3)</i></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-libssh2_publickey_add_ex/">libssh2_publickey_add_ex</a>(3)</code> </p>
