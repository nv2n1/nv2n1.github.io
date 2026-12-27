---
title: "libssh2_session_set_last_error(3)"
name: "libssh2_session_set_last_error"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_set_last_error/"
description: "libssh2_session_set_last_error – sets the internal error state"
---

<p>libssh2_session_set_last_error – sets the internal error state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_set_last_error(LIBSSH2_SESSION *session,
                               int errcode, const char *errmsg)</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>errcode</i> - One of the error codes as defined in the public libssh2 header file.</p>
<p><i>errmsg</i> - If not NULL, a copy of the given string is stored inside the session object as the error message.</p>
<p>This function is provided for high level language wrappers (i.e. Python or Perl) and other libraries that may extend libssh2 with additional features while still relying on its error reporting mechanism.</p> <h2>RETURN VALUE</h2>
<p>Numeric error code corresponding to the the Error Code constants.</p> <h2>AVAILABILITY</h2>
<p>Added in 1.6.1</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_last_error/">libssh2_session_last_error</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_session_last_errno/">libssh2_session_last_errno</a>(3)</b></p>
