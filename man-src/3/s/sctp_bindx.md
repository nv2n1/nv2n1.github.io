---
title: "sctp_bindx(3)"
name: "sctp_bindx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_bindx/"
description: "sctp_bindx – Add or remove bind addresses on a socket."
---

<p>sctp_bindx – Add or remove bind addresses on a socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_bindx(int sd, struct sockaddr * addrs, int addrcnt,
               int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_bindx</b> adds or removes a set of bind addresses passed in the array <i>addrs</i> to/from the socket <i>sd.</i> <i>addrcnt</i> is the number of addresses in the array and the <i>flags</i> paramater indicates if the addresses need to be added or removed.</p>
<p>If <i>sd</i> is an IPv4 socket, the addresses passed must be IPv4 addresses. If <i>sd</i> is an IPv6 socket, the addresses passed can be either IPv4 or IPv6 addresses.</p>
<p><i>addrs</i> is a pointer to an array of one or more socket addresses. Each address is contained in its appropriate structure(i.e. struct sockaddr_in or struct sockaddr_in6). The family of the address type must be used to distinguish the address length. The caller specifies the number of addresses in the array with <i>addrcnt.</i></p>
<p>The <i>flags</i> parameter can be either <b>SCTP_BINDX_ADD_ADDR</b> or <b>SCTP_BINDX_REM_ADDR.</b> An application can use <b>SCTP_BINDX_ADD_ADDR</b> to associate additional addresses with an endpoint after calling <b><a href="/docs/linux/man/2-bind/">bind</a>(2).</b> <b>SCTP_BINDX_REM_ADDR</b> directs SCTP to remove the given addresses from the association. A caller may not remove all addresses from an association. It will fail with <b>EINVAL.</b></p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On failure, -1 is returned, and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>sd</i> is not a valid descriptor.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd><i>sd</i> is a descriptor for a file, not a socket.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Error while copying in or out from the user address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid port or address or trying to remove all addresses from an association.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The address is protected, and the user is not the super-user.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a></b>(3), <b>sctp_sendv</b>(3), <b><a href="/docs/linux/man/3-sctp_send/">sctp_send</a></b>(3), <b><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a></b>(3), <b>sctp_recvv</b>(3), <b><a href="/docs/linux/man/3-sctp_peeloff/">sctp_peeloff</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3), <b><a href="/docs/linux/man/3-sctp_connectx/">sctp_connectx</a></b>(3)</p>
