---
title: "sctp_generic_sendmsg(2)"
name: "sctp_generic_sendmsg"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sctp_generic_sendmsg/"
description: "sctp_generic_sendmsg sctp_generic_sendmsg_iov – send data to a peer"
---

<p><code>sctp_generic_sendmsg</code> <code>sctp_generic_sendmsg_iov</code> – send data to a peer</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int
sctp_generic_sendmsg(int s, void *msg, int msglen, struct sockaddr *to, socklen_t len, struct sctp_sndrcvinfo *sinfo, int flags);
int
sctp_generic_sendmsg_iov(int s, struct iovec *iov, int iovlen, struct sockaddr *to, struct sctp_sndrcvinfo *sinfo, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><code>sctp_generic_sendmsg</code>() and <code>sctp_generic_sendmsg_iov</code>() are the true system calls used by the <a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a>(3) and <a href="/docs/linux/man/3-sctp_send/">sctp_send</a>(3) function calls. These are more efficient since they are true system calls but they are specific to FreeBSD and can be expected <i>not</i> to be present on any other operating system. For detailed usage please see either the <a href="/docs/linux/man/3-sctp_send/">sctp_send</a>(3) or <a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a>(3) function calls.</p> <h2>RETURN VALUES</h2>
<p>The call returns the number of bytes written on success and -1 upon failure.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>s</var> is not a valid descriptor.</dd> 
<dt>[<code>ENOTSOCK</code>]</dt> 
<dd>The argument <var>s</var> is not a socket.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sctp_send/">sctp_send</a>(3), <a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a>(3), sctp_sendmsgx(3), sctp_sendx(3), sctp(4)</p>
