---
title: "sctp_connectx(3)"
name: "sctp_connectx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_connectx/"
description: "sctp_connectx – initiate a connection on an SCTP socket using multiple destination addresses."
---

<p>sctp_connectx – initiate a connection on an SCTP socket using multiple destination addresses.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_connectx(int sd, struct sockaddr * addrs, int addrcnt,
                  sctp_assoc_t  * id);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_connectx</b> initiates a connection to a set of addresses passed in the array <i>addrs</i> to/from the socket <i>sd.</i> <i>addrcnt</i> is the number of addresses in the array.</p>
<p>If <i>sd</i> is an IPv4 socket, the addresses passed must be IPv4 addresses. If <i>sd</i> is an IPv6 socket, the addresses passed can be either IPv4 or IPv6 addresses.</p>
<p><i>addrs</i> is a pointer to an array of one or more socket addresses. Each address is contained in its appropriate structure(i.e. struct sockaddr_in or struct sockaddr_in6). The family of the address type must be used to distinguish the address length. The caller specifies the number of addresses in the array with <i>addrcnt.</i></p>
<p><i>id</i> is a pointer to the association id and, if provided, will be set to the identifier of the newly created association.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On failure, -1 is returned, and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>sd</i> is not a valid descriptor.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd><i>sd</i> is a descriptor for a file, not a socket.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Error while copying in or out from the user address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid port or address.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The address is protected, and the user is not the super-user.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>The socket is already connected.</dd> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>No one listening on the remote address.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>Timeout while attempting connection. The server may be too busy to accept new connections. Note that for IP sockets the timeout may be very long when syncookies are enabled on the server.</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>Network is unreachable.</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Local address is already in use.</dd> 
<dt><b>EINPROGRESS</b></dt> 
<dd>The socket is non-blocking and the connection cannot be completed immediately. It is possible to <b><a href="/docs/linux/man/2-select/">select</a></b>(2) or <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) for completion by selecting the socket for writing. After <b>select</b> indicates writability, use <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) to read the <b>SO_ERROR</b> option at level <b>SOL_SOCKET</b> to determine whether <b>connect</b> completed successfully (<b>SO_ERROR</b> is zero) or unsuccessfully (<b>SO_ERROR</b> is one of the usual error codes listed here, explaining the reason for the failure).</dd> 
<dt><b>EALREADY</b></dt> 
<dd>The socket is non-blocking and a previous connection attempt has not yet been completed.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>No more free local ports or insufficient entries in the routing cache. For <b>PF_INET</b> see the <b>net.ipv4.ip_local_port_range</b> sysctl in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) on how to increase the number of local ports.</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The passed address didn't have the correct address family in its <i>sa_family</i> field.</dd> 
<dt><b>EACCES, EPERM</b></dt> 
<dd>The user tried to connect to a broadcast address without having the socket broadcast flag enabled or the connection request failed because of a local firewall rule.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a></b>(3), <b>sctp_sendv</b>(3), <b><a href="/docs/linux/man/3-sctp_send/">sctp_send</a></b>(3), <b><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a></b>(3), <b>sctp_recvv</b>(3), <b><a href="/docs/linux/man/3-sctp_peeloff/">sctp_peeloff</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3),</p>
