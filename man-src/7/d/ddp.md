---
title: "ddp(7)"
name: "ddp"
section: "7"
letter: "d"
url: "/docs/linux/man/7-ddp/"
description: "ddp – Linux AppleTalk protocol implementation"
---

<p>ddp – Linux AppleTalk protocol implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netatalk/at.h&gt;
ddp_socket = socket(AF_APPLETALK, SOCK_DGRAM, 0);
raw_socket = socket(AF_APPLETALK, SOCK_RAW, protocol);</code></pre><h2>DESCRIPTION</h2>
<p>Linux implements the AppleTalk protocols described in <i>Inside AppleTalk</i>. Only the DDP layer and AARP are present in the kernel. They are designed to be used via the <b>netatalk</b> protocol libraries. This page documents the interface for those who wish or need to use the DDP layer directly.</p>
<p>The communication between AppleTalk and the user program works using a BSD-compatible socket interface. For more information on sockets, see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<p>An AppleTalk socket is created by calling the <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) function with a <b>AF_APPLETALK</b> socket family argument. Valid socket types are <b>SOCK_DGRAM</b> to open a <b>ddp</b> socket or <b>SOCK_RAW</b> to open a <b>raw</b> socket. <i>protocol</i> is the AppleTalk protocol to be received or sent. For <b>SOCK_RAW</b> you must specify <b>ATPROTO_DDP</b>.</p>
<p>Raw sockets may be opened only by a process with effective user ID 0 or when the process has the <b>CAP_NET_RAW</b> capability.</p> <h3>Address format</h3>
<p>An AppleTalk socket address is defined as a combination of a network number, a node number, and a port number.</p>

<pre>struct at_addr {
    unsigned short s_net;
    unsigned char  s_node;
};
struct sockaddr_atalk {
    sa_family_t    sat_family;    /* address family */
    unsigned char  sat_port;      /* port */
    struct at_addr sat_addr;      /* net/node */
};
</pre><p><i>sat_family</i> is always set to <b>AF_APPLETALK</b>. <i>sat_port</i> contains the port. The port numbers below 129 are known as <i>reserved ports</i>. Only processes with the effective user ID 0 or the <b>CAP_NET_BIND_SERVICE</b> capability may <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) to these sockets. <i>sat_addr</i> is the host address. The <i>net</i> member of <i>struct at_addr</i> contains the host network in network byte order. The value of <b>AT_ANYNET</b> is a wildcard and also implies “this network.” The <i>node</i> member of <i>struct at_addr</i> contains the host node number. The value of <b>AT_ANYNODE</b> is a wildcard and also implies “this node.” The value of <b>ATADDR_BCAST</b> is a link local broadcast address.</p> <h3>Socket options</h3>
<p>No protocol-specific socket options are supported.</p> <h3>/proc interfaces</h3>
<p>IP supports a set of <i>/proc</i> interfaces to configure some global AppleTalk parameters. The parameters can be accessed by reading or writing files in the directory <i>/proc/sys/net/atalk/</i>.</p>
<dl> 
<dt><i>aarp-expiry-time</i></dt> 
<dd>The time interval (in seconds) before an AARP cache entry expires.</dd> 
<dt><i>aarp-resolve-time</i></dt> 
<dd>The time interval (in seconds) before an AARP cache entry is resolved.</dd> 
<dt><i>aarp-retransmit-limit</i></dt> 
<dd>The number of retransmissions of an AARP query before the node is declared dead.</dd> 
<dt><i>aarp-tick-time</i></dt> 
<dd>The timer rate (in seconds) for the timer driving AARP.</dd>
</dl>
<p>The default values match the specification and should never need to be changed.</p> <h3>Ioctls</h3>
<p>All ioctls described in <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) apply to DDP.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The user tried to execute an operation without the necessary permissions. These include sending to a broadcast address without having the broadcast flag set, and trying to bind to a reserved port without effective user ID 0 or <b>CAP_NET_BIND_SERVICE</b>.</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Tried to bind to an address already in use.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>A nonexistent interface was requested or the requested source address was not local.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>Operation on a nonblocking socket would block.</dd> 
<dt><b>EALREADY</b></dt> 
<dd>A connection operation on a nonblocking socket is already in progress.</dd> 
<dt><b>ECONNABORTED</b></dt> 
<dd>A connection was closed during an <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2).</dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>No routing table entry matches the destination address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument passed.</dd> 
<dt><b>EISCONN</b></dt> 
<dd><b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) was called on an already connected socket.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>Datagram is bigger than the DDP MTU.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>Network device not available or not capable of sending IP.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><b>SIOCGSTAMP</b> was called on a socket where no packet arrived.</dd> 
<dt><b>ENOMEM</b></dt> 
 
<dt><b>ENOBUFS</b></dt> 
<dd>Not enough memory available.</dd> 
<dt><b>ENOPKG</b></dt> 
<dd>A kernel subsystem was not configured.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Invalid socket option passed.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The operation is defined only on a connected socket, but the socket wasn't connected.</dd> 
<dt><b>EPERM</b></dt> 
<dd>User doesn't have permission to set high priority, make a configuration change, or send signals to the requested process or group.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>The connection was unexpectedly closed or shut down by the other end.</dd> 
<dt><b>ESOCKTNOSUPPORT</b></dt> 
<dd>The socket was unconfigured, or an unknown socket type was requested.</dd>
</dl> <h2>VERSIONS</h2>
<p>AppleTalk is supported by Linux 2.0 or higher. The <i>/proc</i> interfaces exist since Linux 2.2.</p> <h2>NOTES</h2>
<p>Be very careful with the <b>SO_BROADCAST</b> option; it is not privileged in Linux. It is easy to overload the network with careless sending to broadcast addresses.</p> <h3>Compatibility</h3>
<p>The basic AppleTalk socket interface is compatible with <b>netatalk</b> on BSD-derived systems. Many BSD systems fail to check <b>SO_BROADCAST</b> when sending broadcast frames; this can lead to compatibility problems.</p>
<p>The raw socket mode is unique to Linux and exists to support the alternative CAP package and AppleTalk monitoring tools more easily.</p> <h2>BUGS</h2>
<p>There are too many inconsistent error values.</p>
<p>The ioctls used to configure routing tables, devices, AARP tables, and other devices are not yet described.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
