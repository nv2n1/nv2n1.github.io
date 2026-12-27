---
title: "libssh2_agent_sign(3)"
name: "libssh2_agent_sign"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_agent_sign/"
description: "libssh2_agent_sign – sign data, with the help of ssh-agent"
---

<p>libssh2_agent_sign – sign data, with the help of ssh-agent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_agent_sign(LIBSSH2_AGENT *agent,
                   struct libssh2_agent_publickey *identity,
                   unsigned char **sig,
                   size_t *s_len,
                   const unsigned char *data,
                   size_t d_len,
                   const char *method,
                   unsigned int method_len);</code></pre><h2>DESCRIPTION</h2>
<p><i>agent</i> - ssh-agent handle as returned by <b><a href="/docs/linux/man/3-libssh2_agent_init/">libssh2_agent_init</a>(3)</b></p>
<p><i>identity</i> - Public key to authenticate with, as returned by <b><a href="/docs/linux/man/3-libssh2_agent_get_identity/">libssh2_agent_get_identity</a>(3)</b></p>
<p><i>sig</i> - A pointer to a buffer in which to place the signature. The caller is responsible for freeing the signature with LIBSSH2_FREE.</p>
<p><i>s_len</i> - A pointer to the length of the sig parameter.</p>
<p><i>data</i> - The data to sign.</p>
<p><i>d_len</i> - The length of the data parameter.</p>
<p><i>method</i> - A buffer indicating the signing method. This should match the string at the start of identity-&gt;blob.</p>
<p><i>method_len</i> - The length of the method parameter.</p>
<p>Sign data using an ssh-agent. This function can be used in a callback registered with libssh2_session_callback_set2(3) using LIBSSH2_CALLBACK_AUTHAGENT_SIGN to sign an authentication challenge from a server. However, the client is responsible for implementing the code that calls this callback in response to a SSH2_AGENTC_SIGN_REQUEST message.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if succeeded, or a negative value for error.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.11.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_agent_init/">libssh2_agent_init</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_agent_get_identity/">libssh2_agent_get_identity</a>(3)</b> <b><a href="/docs/linux/man/3-libssh2_agent_userauth/">libssh2_agent_userauth</a>(3)</b> <b>libssh2_session_callback_set2(3)</b></p>
