---
title: "libssh2_session_get_read_timeout(3)"
name: "libssh2_session_get_read_timeout"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_get_read_timeout/"
description: "libssh2_session_get_read_timeout – get the timeout for packet read functions"
---

<p>libssh2_session_get_read_timeout – get the timeout for packet read functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
long
libssh2_session_get_read_timeout(LIBSSH2_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the <b>timeout</b> (in seconds) for how long the ssh2 packet receive function calls may wait until they consider the situation an error and return LIBSSH2_ERROR_TIMEOUT.</p>
<p>By default the timeout is 60 seconds.</p> <h2>RETURN VALUE</h2>
<p>The value of the timeout setting.</p> <h2>AVAILABILITY</h2>
<p>Added in 1.10.1</p> <h2>SEE ALSO</h2>
<p><b>libssh2_session_set_read_timeout(3)</b></p>
