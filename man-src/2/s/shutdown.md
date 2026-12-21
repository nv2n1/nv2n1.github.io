---

title: "shutdown(2)"
name: "shutdown"
section: "2"
letter: "s"
url: "/docs/linux/man/2-shutdown/"
description: "shutdown – shut down part of a full-duplex connection"
---

<p>shutdown – shut down part of a full-duplex connection</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int shutdown(int sockfd, int how);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>shutdown</b>() call causes all or part of a full-duplex connection on the socket associated with <i>sockfd</i> to be shut down. If <i>how</i> is <b>SHUT_RD</b>, further receptions will be disallowed. If <i>how</i> is <b>SHUT_WR</b>, further transmissions will be disallowed. If <i>how</i> is <b>SHUT_RDWR</b>, further receptions and transmissions will be disallowed.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>sockfd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid value was specified in <i>how</i> (but see BUGS).</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The specified socket is not connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.4BSD (first appeared in 4.2BSD).</p> <h2>NOTES</h2>
<p>The constants <b>SHUT_RD</b>, <b>SHUT_WR</b>, <b>SHUT_RDWR</b> have the value 0, 1, 2, respectively, and are defined in <i>&lt;sys/socket.h&gt;</i> since glibc-2.1.91.</p> <h2>BUGS</h2>
<p>Checks for the validity of <i>how</i> are done in domain-specific code, and before Linux 3.7 not all domains performed these checks. Most notably, UNIX domain sockets simply ignored invalid values. This problem was fixed for UNIX domain sockets in Linux 3.7.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
