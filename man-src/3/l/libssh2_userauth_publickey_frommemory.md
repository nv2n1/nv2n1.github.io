---
title: "libssh2_userauth_publickey_frommemory(3)"
name: "libssh2_userauth_publickey_frommemory"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_userauth_publickey_frommemory/"
description: "libssh2_userauth_publickey_frommemory – authenticate a session with a public key, read from memory"
---

<p>libssh2_userauth_publickey_frommemory – authenticate a session with a public key, read from memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_userauth_publickey_frommemory(LIBSSH2_SESSION *session,
                                      const char *username,
                                      size_t username_len,
                                      const char *publickeydata,
                                      size_t publickeydata_len,
                                      const char *privatekeydata,
                                      size_t privatekeydata_len,
                                      const char *passphrase);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>username</i> - Remote user name to authenticate as.</p>
<p><i>username_len</i> - Length of username.</p>
<p><i>publickeydata</i> - Buffer containing the contents of a public key file.</p>
<p><i>publickeydata_len</i> - Length of public key data.</p>
<p><i>privatekeydata</i> - Buffer containing the contents of a private key file.</p>
<p><i>privatekeydata_len</i> - Length of private key data.</p>
<p><i>passphrase</i> - Passphrase to use when decoding private key file.</p>
<p>Attempt public key authentication using either a public key file or a PEM encoded private key file stored in memory. When providing a private key, the public key is automatically extracted from it. When providing both, the passed public key takes precedence.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SOCKET_TIMEOUT</i> -</p>
<p><i>LIBSSH2_ERROR_PUBLICKEY_UNVERIFIED</i> - The username/public key combination was invalid.</p>
<p><i>LIBSSH2_ERROR_AUTHENTICATION_FAILED</i> - Authentication using the supplied public key was not accepted.</p> <h2>AVAILABILITY</h2>
<p>libssh2_userauth_publickey_frommemory was added in libssh2 1.6.0 Supported with OpenSSL, WinCNG, mbedTLS, OS/400 crypto backends.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
