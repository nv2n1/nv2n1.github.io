---
title: "libssh2_session_set_read_timeout(3)"
name: "libssh2_session_set_read_timeout"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_set_read_timeout/"
description: "libssh2_session_set_read_timeout – set timeout for packet read functions"
---

<p>libssh2_session_set_read_timeout – set timeout for packet read functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
void
libssh2_session_set_read_timeout(LIBSSH2_SESSION *session, long timeout);</code></pre><h2>DESCRIPTION</h2>
<p>Set the <b>timeout</b> in seconds for how long libssh2 packet read function calls may wait until they consider the situation an error and return LIBSSH2_ERROR_TIMEOUT.</p>
<p>By default or if you set the timeout to zero, the timeout will be set to 60 seconds.</p> <h2>RETURN VALUE</h2>
<p>Nothing</p> <h2>AVAILABILITY</h2>
<p>Added in 1.10.1</p> <h2>SEE ALSO</h2>
<p><b>libssh2_session_get_read_timeout(3)</b></p>
