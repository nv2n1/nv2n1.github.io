---

title: "libssh2_init(3)"
name: "libssh2_init"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_init/"
description: "libssh2_init – global library initialization"
---

<p>libssh2_init – global library initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
#define LIBSSH2_INIT_NO_CRYPTO 0x0001
int
libssh2_init(int flags);</code></pre><h2>DESCRIPTION</h2>
<p>Initialize the libssh2 functions. This typically initialize the crypto library. It uses a global state, and is not thread safe -- you must make sure this function is not called concurrently.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 if succeeded, or a negative value for error.</p> <h2>AVAILABILITY</h2>
<p>Added in libssh2 1.2.5</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libssh2_exit/">libssh2_exit</a>(3)</b></p>
