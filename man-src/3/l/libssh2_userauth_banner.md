---
title: "libssh2_userauth_banner(3)"
name: "libssh2_userauth_banner"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_userauth_banner/"
description: "libssh2_userauth_banner – get the server's userauth banner message"
---

<p>libssh2_userauth_banner – get the server's userauth banner message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_userauth_banner(LIBSSH2_SESSION *session, char **banner);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>banner</i> - Should point to a pointer that gets filled with banner message.</p>
<p>After an authentication has been attempted, such as a <b>SSH_USERAUTH_NONE</b> request sent by <b><a href="/docs/linux/man/3-libssh2_userauth_list/">libssh2_userauth_list</a>(3)</b>, this function can be called to retrieve the userauth banner sent by the server. If no such banner is sent, or if an authentication has not yet been attempted, returns LIBSSH2_ERROR_MISSING_USERAUTH_BANNER.</p> <h2>RETURN VALUE</h2>
<p>On success returns 0 and an UTF-8 NUL-terminated string is stored in the <i>banner</i>. This string is internally managed by libssh2 and will be deallocated upon session termination. On failure returns LIBSSH2_ERROR_MISSING_USERAUTH_BANNER.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3),</b> <b><a href="/docs/linux/man/3-libssh2_userauth_list/">libssh2_userauth_list</a>(3)</b></p>
