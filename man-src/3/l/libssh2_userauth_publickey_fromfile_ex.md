---

title: "libssh2_userauth_publickey_fromfile_ex(3)"
name: "libssh2_userauth_publickey_fromfile_ex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_userauth_publickey_fromfile_ex/"
description: "libssh2_userauth_publickey_fromfile_ex – authenticate a session with a public key, read from a file"
---

<p>libssh2_userauth_publickey_fromfile_ex – authenticate a session with a public key, read from a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_userauth_publickey_fromfile_ex(LIBSSH2_SESSION *session,
                                       const char *username,
                                       unsigned int username_len,
                                       const char *publickey,
                                       const char *privatekey,
                                       const char *passphrase);</code></pre><h2>DESCRIPTION</h2>
<p><i>session</i> - Session instance as returned by <b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
<p><i>username</i> - Pointer to user name to authenticate as.</p>
<p><i>username_len</i> - Length of <i>username</i>.</p>
<p><i>publickey</i> - Path name of the public key file. (e.g. /etc/ssh/hostkey.pub). If libssh2 is built against OpenSSL, this option can be set to NULL.</p>
<p><i>privatekey</i> - Path name of the private key file. (e.g. /etc/ssh/hostkey)</p>
<p><i>passphrase</i> - Passphrase to use when decoding <i>privatekey</i>.</p>
<p>Attempt public key authentication using either a public key file or a PEM encoded private key file stored on disk. When providing a private key, the public key is automatically extracted from it. When providing both, the passed public key takes precedence.</p> <h2>RETURN VALUE</h2>
<p>Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it is not really a failure per se.</p> <h2>ERRORS</h2>
<p><i>LIBSSH2_ERROR_FILE</i> - An issue opening, reading or parsing the disk file.</p>
<p><i>LIBSSH2_ERROR_ALLOC</i> - An internal memory allocation call failed.</p>
<p><i>LIBSSH2_ERROR_SOCKET_SEND</i> - Unable to send data on socket.</p>
<p><i>LIBSSH2_ERROR_SOCKET_TIMEOUT</i> -</p>
<p><i>LIBSSH2_ERROR_PUBLICKEY_UNVERIFIED</i> - The username/public key combination was invalid.</p>
<p><i>LIBSSH2_ERROR_AUTHENTICATION_FAILED</i> - Authentication using the supplied public key was not accepted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_session_init_ex/">libssh2_session_init_ex</a>(3)</b></p>
