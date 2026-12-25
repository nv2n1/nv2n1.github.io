---

title: "libssh2_agent_userauth(3)"
name: "libssh2_agent_userauth"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_agent_userauth/"
description: "libssh2_agent_userauth – authenticate a session with a public key, with the help of ssh-agent"
---

<p>libssh2_agent_userauth – authenticate a session with a public key, with the help of ssh-agent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_agent_userauth(LIBSSH2_AGENT *agent,
                       const char *username,
                       struct libssh2_agent_publickey *identity);</code></pre><h2>DESCRIPTION</h2>
<p><i>agent</i> - ssh-agent handle as returned by <b><a href="/docs/linux/man/3-libssh2_agent_init/">libssh2_agent_init</a>(3)</b></p>
<p><i>username</i> - Remote user name to authenticate as.</p>
<p><i>identity</i> - Public key to authenticate with, as returned by <b><a href="/docs/linux/man/3-libssh2_agent_get_identity/">libssh2_agent_get_identity</a>(3)</b></p>
<p>Attempt public key authentication with the help of ssh-agent.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if succeeded, or a negative value for error.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.2</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_agent_init/">libssh2_agent_init</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_agent_get_identity/">libssh2_agent_get_identity</a>(3)</b> <b>libssh2_agent_sign(3)</b></p>
