---

title: "libssh2_userauth_hostbased_fromfile(3)"
name: "libssh2_userauth_hostbased_fromfile"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_userauth_hostbased_fromfile/"
description: "libssh2_userauth_hostbased_fromfile – convenience macro for libssh2_userauth_hostbased_fromfile_ex(3) calls"
---

<p>libssh2_userauth_hostbased_fromfile – convenience macro for <i><a href="/docs/linux/man/3-libssh2_userauth_hostbased_fromfile_ex/">libssh2_userauth_hostbased_fromfile_ex</a>(3)</i> calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_userauth_hostbased_fromfile(LIBSSH2_SESSION *session,
                                    const char *username,
                                    const char *publickey,
                                    const char *privatekey,
                                    const char *passphrase,
                                    const char *hostname);</code></pre><h2>DESCRIPTION</h2>
<p>This is a macro defined in a public libssh2 header file that is using the underlying function <i><a href="/docs/linux/man/3-libssh2_userauth_hostbased_fromfile_ex/">libssh2_userauth_hostbased_fromfile_ex</a>(3)</i>.</p> <h2>RETURN VALUE</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_userauth_hostbased_fromfile_ex/">libssh2_userauth_hostbased_fromfile_ex</a>(3)</i></p> <h2>ERRORS</h2>
<p>See <i><a href="/docs/linux/man/3-libssh2_userauth_hostbased_fromfile_ex/">libssh2_userauth_hostbased_fromfile_ex</a>(3)</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_userauth_hostbased_fromfile_ex/">libssh2_userauth_hostbased_fromfile_ex</a>(3)</b></p>
