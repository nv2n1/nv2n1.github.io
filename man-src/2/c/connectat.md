---
title: "connectat(2)"
name: "connectat"
section: "2"
letter: "c"
url: "/docs/linux/man/2-connectat/"
description: "connectat – initiate a connection on a socket"
---

<p><code>connectat</code> – initiate a connection on a socket</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;fcntl.h&gt;
int
connectat(int fd, int s, const struct sockaddr *name, socklen_t namelen);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>connectat</code>() system call initiates a connection on a socket. When passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the behavior is identical to a call to <a href="/docs/linux/man/2-connect/">connect</a>(2). Otherwise, <code>connectat</code>() works like the <a href="/docs/linux/man/2-connect/">connect</a>(2) system call with two exceptions:</p>

<ol> <li>It is limited to sockets in the PF_LOCAL domain.  </li> <li>If the file path stored in the <var>sun_path</var> field of the sockaddr_un structure is a relative path, it is located relative to the directory associated with the file descriptor <var>fd</var>.</li>
</ol> <h2>RETURN VALUES</h2>
<p>The <code>connectat</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>connectat</code>() system call may fail with the same errors as the <a href="/docs/linux/man/2-connect/">connect</a>(2) system call or with the following errors:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>sun_path</var> field does not specify an absolute path and the <var>fd</var> argument is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>sun_path</var> field is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bindat(2), <a href="/docs/linux/man/2-connect/">connect</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), unix(4)</p> <h2>AUTHORS</h2>
<p>The <code>connectat</code> was developed by Pawel Jakub Dawidek &lt;<a href="mailto:pawel@dawidek.net">pawel@dawidek.net</a>&gt; under sponsorship from the FreeBSD Foundation.</p>
