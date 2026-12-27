---
title: "libssh2_agent_get_identity_path(3)"
name: "libssh2_agent_get_identity_path"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_agent_get_identity_path/"
description: "libssh2_agent_get_identity_path – gets the custom ssh-agent socket path"
---

<p>libssh2_agent_get_identity_path – gets the custom ssh-agent socket path</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
const char *
libssh2_agent_get_identity_path(LIBSSH2_AGENT *agent);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the custom agent identity socket path if set using libssh2_agent_set_identity_path()</p>
 <h2>RETURN VALUE</h2>
<p>Returns the socket path on disk.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.9</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_agent_init/">libssh2_agent_init</a>(3)</b> <b>libssh2_agent_set_identity_path(3)</b></p>
