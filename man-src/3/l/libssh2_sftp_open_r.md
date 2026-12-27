---
title: "libssh2_sftp_open_r(3)"
name: "libssh2_sftp_open_r"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_sftp_open_r/"
description: "libssh2_sftp_open_r – convenience macro for libssh2_sftp_open_ex_r(3) calls"
---

<p>libssh2_sftp_open_r – convenience macro for <i>libssh2_sftp_open_ex_r(3)</i> calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#include &lt;libssh2_sftp.h&gt;
LIBSSH2_SFTP_HANDLE *
libssh2_sftp_open_r(LIBSSH2_SFTP *sftp, const char *filename,
                    unsigned long flags,
                    long mode,
                    LIBSSH2_SFTP_ATTRIBUTES *attrs);</code></pre><h2>DESCRIPTION</h2>
<p>This is a macro defined in a public libssh2 header file that is using the underlying function <i>libssh2_sftp_open_ex_r(3)</i>.</p> <h2>RETURN VALUE</h2>
<p>See <i>libssh2_sftp_open_ex_r(3)</i></p> <h2>ERRORS</h2>
<p>See <i>libssh2_sftp_open_ex_r(3)</i></p> <h2>SEE ALSO</h2>
<p><b>libssh2_sftp_open_ex_r(3)</b></p>
