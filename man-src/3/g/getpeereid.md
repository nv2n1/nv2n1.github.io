---

title: "getpeereid(3)"
name: "getpeereid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpeereid/"
description: "getpeereid – get the effective credentials of a UNIX-domain peer"
---

<p><code>getpeereid</code> – get the effective credentials of a UNIX-domain peer</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;unistd.h&gt; (See
    libbsd(7) for include usage.)
  
  int
  
  getpeereid(int
    s, uid_t *euid,
    gid_t *egid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getpeereid</code>() function returns the effective user and group IDs of the peer connected to a UNIX-domain socket. The argument <var>s</var> must be a UNIX-domain socket (unix(4)) of type <code>SOCK_STREAM</code> on which either <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-listen/">listen</a>(2) have been called. The effective used ID is placed in <var>euid</var>, and the effective group ID in <var>egid</var>.</p>
<p>The credentials returned to the <a href="/docs/linux/man/2-listen/">listen</a>(2) caller are those of its peer at the time it called <a href="/docs/linux/man/2-connect/">connect</a>(2); the credentials returned to the <a href="/docs/linux/man/2-connect/">connect</a>(2) caller are those of its peer at the time it called <a href="/docs/linux/man/2-listen/">listen</a>(2). This mechanism is reliable; there is no way for either side to influence the credentials returned to its peer except by calling the appropriate system call (i.e., either <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-listen/">listen</a>(2)) under different effective credentials.</p>
<p>One common use of this routine is for a UNIX-domain server to verify the credentials of its client. Likewise, the client can verify the credentials of the server.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>On FreeBSD, <code>getpeereid</code>() is implemented in terms of the <code>LOCAL_PEERCRED</code> unix(4) socket option.</p> <h2>RETURN VALUES</h2>
<p>The <code>getpeereid</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>getpeereid</code>() function fails if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>s</var> is not a valid descriptor.</dd> 
<dt>[<code>ENOTSOCK</code>]</dt> 
<dd>The argument <var>s</var> is a file, not a socket.</dd> 
<dt>[<code>ENOTCONN</code>]</dt> 
<dd>The argument <var>s</var> does not refer to a socket on which <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-listen/">listen</a>(2) have been called.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>s</var> does not refer to a socket of type <code>SOCK_STREAM</code>, or the kernel returned invalid data.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-connect/">connect</a>(2), <a href="/docs/linux/man/2-getpeername/">getpeername</a>(2), <a href="/docs/linux/man/2-getsockname/">getsockname</a>(2), <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-listen/">listen</a>(2), unix(4)</p> <h2>HISTORY</h2>
<p>The <code>getpeereid</code>() function appeared in FreeBSD 4.6, NetBSD 5.0 and OpenBSD 3.0.</p>
