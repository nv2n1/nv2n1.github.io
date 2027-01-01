---
title: "sctp_generic_recvmsg(2)"
name: "sctp_generic_recvmsg"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sctp_generic_recvmsg/"
description: "sctp_generic_recvmsg – receive data from a peer"
---

<p><code>sctp_generic_recvmsg</code> – receive data from a peer</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int
sctp_generic_recvmsg(int s, struct iovec *iov, int iovlen, struct sockaddr *from, socklen_t *fromlen, struct sctp_sndrcvinfo *sinfo, int *msgflags);</code></pre><h2>DESCRIPTION</h2>
<p><code>sctp_generic_recvmsg</code>() is the true system call used by the <a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a>(3) function call. This call is more efficient since it is a true system call but it is specific to FreeBSD and can be expected <i>not</i> to be present on any other operating system. For detailed usage please see the <a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a>(3) function call.</p> <h2>RETURN VALUES</h2>
<p>The call returns the number of bytes read on success and -1 upon failure.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>s</var> is not a valid descriptor.</dd> 
<dt>[<code>ENOTSOCK</code>]</dt> 
<dd>The argument <var>s</var> is not a socket.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a>(3), sctp(4)</p>
