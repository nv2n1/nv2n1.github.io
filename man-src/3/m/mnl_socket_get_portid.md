---
title: "mnl_socket_get_portid(3)"
name: "mnl_socket_get_portid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mnl_socket_get_portid/"
description: "socket – Netlink socket helpers"
---

<p>socket – Netlink socket helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int mnl_socket_get_fd (const struct mnl_socket *nl)
unsigned int mnl_socket_get_portid (const struct mnl_socket *nl)
struct mnl_socket * mnl_socket_open (int bus)
struct mnl_socket * mnl_socket_open2 (int bus, int flags)
struct mnl_socket * mnl_socket_fdopen (int fd)
int mnl_socket_bind (struct mnl_socket *nl, unsigned int groups, pid_t pid)
ssize_t mnl_socket_sendto (const struct mnl_socket *nl, const void *buf, size_t len)
ssize_t mnl_socket_recvfrom (const struct mnl_socket *nl, void *buf, size_t bufsiz)
int mnl_socket_close (struct mnl_socket *nl)
int mnl_socket_setsockopt (const struct mnl_socket *nl, int type, void *buf, socklen_t len)
int mnl_socket_getsockopt (const struct mnl_socket *nl, int type, void *buf, socklen_t *len)</code></pre> <h2>Function Documentation</h2> <h3>int mnl_socket_bind (struct mnl_socket * nl, unsigned int groups, pid_t pid)</h3>
<p>mnl_socket_bind - bind netlink socket</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b>
<br/>
<i>groups</i> the group of message you're interested in
<br/>
<i>pid</i> the port ID you want to use (use zero for automatic selection)</p>
<p>On error, this function returns -1 and errno is appropriately set. On success, 0 is returned. You can use MNL_SOCKET_AUTOPID which is 0 for automatic port ID selection.</p>
<p>Definition at line <b>193</b> of file <b>socket.c</b>.</p> <h3>int mnl_socket_close (struct mnl_socket * nl)</h3>
<p>mnl_socket_close - close a given netlink socket</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b></p>
<p>On error, this function returns -1 and errno is appropriately set. On success, it returns 0.</p>
<p>Definition at line <b>296</b> of file <b>socket.c</b>.</p> <h3>struct mnl_socket * mnl_socket_fdopen (int fd)</h3>
<p>mnl_socket_fdopen - associates a mnl_socket object with pre-existing socket.</p>
<p><b>Parameters</b></p>
<p><i>fd</i> pre-existing socket descriptor.</p>
<p>On error, it returns NULL and errno is appropriately set. Otherwise, it returns a valid pointer to the mnl_socket structure. It also sets the portID if the socket fd is already bound and it is AF_NETLINK.</p>

<p>Note that <b>mnl_socket_get_portid()</b> returns 0 if this function is used with non-netlink socket.</p>
<p>Definition at line <b>161</b> of file <b>socket.c</b>.</p> <h3>int mnl_socket_get_fd (const struct mnl_socket * nl)</h3>
<p>mnl_socket_get_fd - obtain file descriptor from netlink socket</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b></p>
<p>This function returns the file descriptor of a given netlink socket.</p>
<p>Definition at line <b>85</b> of file <b>socket.c</b>.</p> <h3>unsigned int mnl_socket_get_portid (const struct mnl_socket * nl)</h3>
<p>mnl_socket_get_portid - obtain Netlink PortID from netlink socket</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b></p>
<p>This function returns the Netlink PortID of a given netlink socket. It's a common mistake to assume that this PortID equals the process ID which is not always true. This is the case if you open more than one socket that is binded to the same Netlink subsystem from the same process.</p>
<p>Definition at line <b>99</b> of file <b>socket.c</b>.</p> <h3>int mnl_socket_getsockopt (const struct mnl_socket * nl, int type, void * buf, socklen_t * len)</h3>
<p>mnl_socket_getsockopt - get a Netlink socket option</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b>
<br/>
<i>type</i> type of Netlink socket options
<br/>
<i>buf</i> pointer to the buffer to store the value of this option
<br/>
<i>len</i> size of the information written in the buffer</p>
<p>On error, this function returns -1 and errno is appropriately set.</p>
<p>Definition at line <b>343</b> of file <b>socket.c</b>.</p> <h3>struct mnl_socket * mnl_socket_open (int bus)</h3>
<p>mnl_socket_open - open a netlink socket</p>
<p><b>Parameters</b></p>
<p><i>bus</i> the netlink socket bus ID (see NETLINK_* constants)</p>
<p>On error, it returns NULL and errno is appropriately set. Otherwise, it returns a valid pointer to the mnl_socket structure.</p>
<p>Definition at line <b>128</b> of file <b>socket.c</b>.</p> <h3>struct mnl_socket * mnl_socket_open2 (int bus, int flags)</h3>
<p>mnl_socket_open2 - open a netlink socket with appropriate flags</p>
<p><b>Parameters</b></p>
<p><i>bus</i> the netlink socket bus ID (see NETLINK_* constants)
<br/>
<i>flags</i> the netlink socket flags (see SOCK_* constants in <a href="/docs/linux/man/2-socket/">socket</a>(2))</p>
<p>This is similar to <b>mnl_socket_open()</b>, but allows one to set flags like SOCK_CLOEXEC at socket creation time (useful for multi-threaded programs performing exec calls).</p>

<p>On error, it returns NULL and errno is appropriately set. Otherwise, it returns a valid pointer to the mnl_socket structure.</p>
<p>Definition at line <b>145</b> of file <b>socket.c</b>.</p> <h3>ssize_t mnl_socket_recvfrom (const struct mnl_socket * nl, void * buf, size_t bufsiz)</h3>
<p>mnl_socket_recvfrom - receive a netlink message</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b>
<br/>
<i>buf</i> buffer that you want to use to store the netlink message
<br/>
<i>bufsiz</i> size of the buffer passed to store the netlink message</p>
<p>On error, it returns -1 and errno is appropriately set. If errno is set to ENOSPC, it means that the buffer that you have passed to store the netlink message is too small, so you have received a truncated message. To avoid this, you have to allocate a buffer of MNL_SOCKET_BUFFER_SIZE (which is 8KB, see linux/netlink.h for more information). Using this buffer size ensures that your buffer is big enough to store the netlink message without truncating it.</p>
<p>Definition at line <b>256</b> of file <b>socket.c</b>.</p> <h3>ssize_t mnl_socket_sendto (const struct mnl_socket * nl, const void * buf, size_t len)</h3>
<p>mnl_socket_sendto - send a netlink message of a certain size</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b>
<br/>
<i>buf</i> buffer containing the netlink message to be sent
<br/>
<i>len</i> number of bytes in the buffer that you want to send</p>
<p>On error, it returns -1 and errno is appropriately set. Otherwise, it returns the number of bytes sent.</p>
<p>Definition at line <b>232</b> of file <b>socket.c</b>.</p> <h3>int mnl_socket_setsockopt (const struct mnl_socket * nl, int type, void * buf, socklen_t len)</h3>
<p>mnl_socket_setsockopt - set Netlink socket option</p>
<p><b>Parameters</b></p>
<p><i>nl</i> netlink socket obtained via <b>mnl_socket_open()</b>
<br/>
<i>type</i> type of Netlink socket options
<br/>
<i>buf</i> the buffer that contains the data about this option
<br/>
<i>len</i> the size of the buffer passed</p>
<p>This function allows you to set some Netlink socket option. As of writing this (see linux/netlink.h), the existing options are:</p>

<pre> - \#define NETLINK_ADD_MEMBERSHIP  1
 - \#define NETLINK_DROP_MEMBERSHIP 2
 - \#define NETLINK_PKTINFO         3
 - \#define NETLINK_BROADCAST_ERROR 4
 - \#define NETLINK_NO_ENOBUFS      5
</pre>
<p>In the early days, Netlink only supported 32 groups expressed in a 32-bits mask. However, since 2.6.14, Netlink may have up to 2^32 multicast groups but you have to use setsockopt() with NETLINK_ADD_MEMBERSHIP to join a given multicast group. This function internally calls setsockopt() to join a given netlink multicast group. You can still use mnl_bind() and the 32-bit mask to join a set of Netlink multicast groups.</p>

<p>On error, this function returns -1 and errno is appropriately set.</p>
<p>Definition at line <b>328</b> of file <b>socket.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmnl from the source code.</p>
