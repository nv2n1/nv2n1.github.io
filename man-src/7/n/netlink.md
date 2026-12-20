---
title: "netlink(7)"
name: "netlink"
section: "7"
letter: "n"
url: "/docs/linux/man/7-netlink/"
description: "netlink – communication between kernel and user space (AF_NETLINK)"
---

<p>netlink – communication between kernel and user space (AF_NETLINK)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;linux/netlink.h&gt;
netlink_socket = socket(AF_NETLINK, socket_type, netlink_family);</code></pre><h2>DESCRIPTION</h2>
<p>Netlink is used to transfer information between the kernel and user-space processes. It consists of a standard sockets-based interface for user space processes and an internal kernel API for kernel modules. The internal kernel interface is not documented in this manual page. There is also an obsolete netlink interface via netlink character devices; this interface is not documented here, and is provided only for backward compatibility.</p>
<p>Netlink is a datagram-oriented service. Both <b>SOCK_RAW</b> and <b>SOCK_DGRAM</b> are valid values for <i>socket_type</i>. However, the netlink protocol does not distinguish between datagram and raw sockets.</p>
<p><i>netlink_family</i> selects the kernel module or netlink group to communicate with. The currently assigned netlink families are:</p>
<dl> 
<dt><b>NETLINK_ROUTE</b></dt> 
<dd>Receives routing and link updates and may be used to modify the routing tables (both IPv4 and IPv6), IP addresses, link parameters, neighbor setups, queueing disciplines, traffic classes, and packet classifiers (see <b><a href="/docs/linux/man/7-rtnetlink/">rtnetlink</a></b>(7)).</dd> 
<dt><b>NETLINK_W1</b> (Linux 2.6.13 to Linux 2.16.17)</dt> 
<dd>Messages from 1-wire subsystem.</dd> 
<dt><b>NETLINK_USERSOCK</b></dt> 
<dd>Reserved for user-mode socket protocols.</dd> 
<dt><b>NETLINK_FIREWALL</b> (up to and including Linux 3.4)</dt> 
<dd>Transport IPv4 packets from netfilter to user space. Used by <i>ip_queue</i> kernel module. After a long period of being declared obsolete (in favor of the more advanced <i>nfnetlink_queue</i> feature), <b>NETLINK_FIREWALL</b> was removed in Linux 3.5.</dd> 
<dt><b>NETLINK_SOCK_DIAG</b> (since Linux 3.3)</dt> 
<dd>Query information about sockets of various protocol families from the kernel (see <b><a href="/docs/linux/man/7-sock_diag/">sock_diag</a></b>(7)).</dd> 
<dt><b>NETLINK_INET_DIAG</b> (since Linux 2.6.14)</dt> 
<dd>An obsolete synonym for <b>NETLINK_SOCK_DIAG</b>.</dd> 
<dt><b>NETLINK_NFLOG</b> (up to and including Linux 3.16)</dt> 
<dd>Netfilter/iptables ULOG.</dd> 
<dt><b>NETLINK_XFRM</b></dt> 
<dd>IPsec.</dd> 
<dt><b>NETLINK_SELINUX</b> (since Linux 2.6.4)</dt> 
<dd>SELinux event notifications.</dd> 
<dt><b>NETLINK_ISCSI</b> (since Linux 2.6.15)</dt> 
<dd>Open-iSCSI.</dd> 
<dt><b>NETLINK_AUDIT</b> (since Linux 2.6.6)</dt> 
<dd>Auditing.</dd> 
<dt><b>NETLINK_FIB_LOOKUP</b> (since Linux 2.6.13)</dt> 
<dd>Access to FIB lookup from user space.</dd> 
<dt><b>NETLINK_CONNECTOR</b> (since Linux 2.6.14)</dt> 
<dd>Kernel connector. See <i>Documentation/driver-api/connector.rst</i> (or <i>/Documentation/connector/connector.*</i> in Linux 5.2 and earlier) in the Linux kernel source tree for further information.</dd> 
<dt><b>NETLINK_NETFILTER</b> (since Linux 2.6.14)</dt> 
<dd>Netfilter subsystem.</dd> 
<dt><b>NETLINK_SCSITRANSPORT</b> (since Linux 2.6.19)</dt> 
<dd>SCSI Transports.</dd> 
<dt><b>NETLINK_RDMA</b> (since Linux 3.0)</dt> 
<dd>Infiniband RDMA.</dd> 
<dt><b>NETLINK_IP6_FW</b> (up to and including Linux 3.4)</dt> 
<dd>Transport IPv6 packets from netfilter to user space. Used by <i>ip6_queue</i> kernel module.</dd> 
<dt><b>NETLINK_DNRTMSG</b></dt> 
<dd>DECnet routing messages.</dd> 
<dt><b>NETLINK_KOBJECT_UEVENT</b> (since Linux 2.6.10)</dt> 
<dd>Kernel messages to user space.</dd> 
<dt><b>NETLINK_GENERIC</b> (since Linux 2.6.15)</dt> 
<dd>Generic netlink family for simplified netlink usage.</dd> 
<dt><b>NETLINK_CRYPTO</b> (since Linux 3.2)</dt> 
<dd>Netlink interface to request information about ciphers registered with the kernel crypto API as well as allow configuration of the kernel crypto API.</dd>
</dl>
<p>Netlink messages consist of a byte stream with one or multiple <i>nlmsghdr</i> headers and associated payload. The byte stream should be accessed only with the standard <b>NLMSG_*</b> macros. See <b><a href="/docs/linux/man/3-netlink/">netlink</a></b>(3) for further information.</p>
<p>In multipart messages (multiple <i>nlmsghdr</i> headers with associated payload in one byte stream) the first and all following headers have the <b>NLM_F_MULTI</b> flag set, except for the last header which has the type <b>NLMSG_DONE</b>.</p>
<p>After each <i>nlmsghdr</i> the payload follows.</p>

<pre>struct nlmsghdr {
    __u32 nlmsg_len;    /* Size of message including header */
    __u16 nlmsg_type;   /* Type of message content */
    __u16 nlmsg_flags;  /* Additional flags */
    __u32 nlmsg_seq;    /* Sequence number */
    __u32 nlmsg_pid;    /* Sender port ID */
};
</pre><p><i>nlmsg_type</i> can be one of the standard message types: <b>NLMSG_NOOP</b> message is to be ignored, <b>NLMSG_ERROR</b> message signals an error and the payload contains an <i>nlmsgerr</i> structure, <b>NLMSG_DONE</b> message terminates a multipart message. Error messages get the original request appended, unless the user requests to cap the error message, and get extra error data if requested.</p>

<pre>struct nlmsgerr {
    int error;        /* Negative errno or 0 for acknowledgements */
    struct nlmsghdr msg;  /* Message header that caused the error */
    /*
     * followed by the message contents
     * unless NETLINK_CAP_ACK was set
     * or the ACK indicates success (error == 0).
     * For example Generic Netlink message with attributes.
     * message size is aligned with NLMSG_ALIGN()
     */
    /*
     * followed by TLVs defined in enum nlmsgerr_attrs
     * if NETLINK_EXT_ACK was set
     */
};
</pre><p>A netlink family usually specifies more message types, see the appropriate manual pages for that, for example, <b><a href="/docs/linux/man/7-rtnetlink/">rtnetlink</a></b>(7) for <b>NETLINK_ROUTE</b>.</p>
<table> <tr style="border-bottom-style: solid;"> <td colspan="2">Standard flag bits in <i>nlmsg_flags</i></td> </tr> <tr> <td><b>NLM_F_REQUEST</b></td> <td>Must be set on all request messages.</td> </tr> <tr> <td><b>NLM_F_MULTI</b></td> <td>The message is part of a multipart message terminated by NLMSG_DONE .</td> </tr> <tr> <td><b>NLM_F_ACK</b></td> <td>Request for an acknowledgement on success.</td> </tr> <tr> <td><b>NLM_F_ECHO</b></td> <td>Echo this request.</td> </tr>
</table>
<table> <tr style="border-bottom-style: solid;"> <td colspan="2">Additional flag bits for GET requests</td> </tr> <tr> <td><b>NLM_F_ROOT</b></td> <td>Return the complete table instead of a single entry.</td> </tr> <tr> <td><b>NLM_F_MATCH</b></td> <td>Return all entries matching criteria passed in message content. Not implemented yet.</td> </tr> <tr> <td><b>NLM_F_ATOMIC</b></td> <td>Return an atomic snapshot of the table.</td> </tr> <tr> <td><b>NLM_F_DUMP</b></td> <td>Convenience macro; equivalent to (NLM_F_ROOT|NLM_F_MATCH).</td> </tr>
</table>
<p>Note that <b>NLM_F_ATOMIC</b> requires the <b>CAP_NET_ADMIN</b> capability or an effective UID of 0.</p>
<table> <tr style="border-bottom-style: solid;"> <td colspan="2">Additional flag bits for NEW requests</td> </tr> <tr> <td><b>NLM_F_REPLACE</b></td> <td>Replace existing matching object.</td> </tr> <tr> <td><b>NLM_F_EXCL</b></td> <td>Don't replace if the object already exists.</td> </tr> <tr> <td><b>NLM_F_CREATE</b></td> <td>Create object if it doesn't already exist.</td> </tr> <tr> <td><b>NLM_F_APPEND</b></td> <td>Add to the end of the object list.</td> </tr>
</table>
<p><i>nlmsg_seq</i> and <i>nlmsg_pid</i> are used to track messages. <i>nlmsg_pid</i> shows the origin of the message. Note that there isn't a 1:1 relationship between <i>nlmsg_pid</i> and the PID of the process if the message originated from a netlink socket. See the <b>ADDRESS FORMATS</b> section for further information.</p>
<p>Both <i>nlmsg_seq</i> and <i>nlmsg_pid</i> are opaque to netlink core.</p>
<p>Netlink is not a reliable protocol. It tries its best to deliver a message to its destination(s), but may drop messages when an out-of-memory condition or other error occurs. For reliable transfer the sender can request an acknowledgement from the receiver by setting the <b>NLM_F_ACK</b> flag. An acknowledgement is an <b>NLMSG_ERROR</b> packet with the error field set to 0. The application must generate acknowledgements for received messages itself. The kernel tries to send an <b>NLMSG_ERROR</b> message for every failed packet. A user process should follow this convention too.</p>
<p>However, reliable transmissions from kernel to user are impossible in any case. The kernel can't send a netlink message if the socket buffer is full: the message will be dropped and the kernel and the user-space process will no longer have the same view of kernel state. It is up to the application to detect when this happens (via the <b>ENOBUFS</b> error returned by <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2)) and resynchronize.</p> <h3>Address formats</h3>
<p>The <i>sockaddr_nl</i> structure describes a netlink client in user space or in the kernel. A <i>sockaddr_nl</i> can be either unicast (only sent to one peer) or sent to netlink multicast groups (<i>nl_groups</i> not equal 0).</p>

<pre>struct sockaddr_nl {
    sa_family_t     nl_family;  /* AF_NETLINK */
    unsigned short  nl_pad;     /* Zero */
    pid_t           nl_pid;     /* Port ID */
    __u32           nl_groups;  /* Multicast groups mask */
};
</pre><p><i>nl_pid</i> is the unicast address of netlink socket. It's always 0 if the destination is in the kernel. For a user-space process, <i>nl_pid</i> is usually the PID of the process owning the destination socket. However, <i>nl_pid</i> identifies a netlink socket, not a process. If a process owns several netlink sockets, then <i>nl_pid</i> can be equal to the process ID only for at most one socket. There are two ways to assign <i>nl_pid</i> to a netlink socket. If the application sets <i>nl_pid</i> before calling <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), then it is up to the application to make sure that <i>nl_pid</i> is unique. If the application sets it to 0, the kernel takes care of assigning it. The kernel assigns the process ID to the first netlink socket the process opens and assigns a unique <i>nl_pid</i> to every netlink socket that the process subsequently creates.</p>
<p><i>nl_groups</i> is a bit mask with every bit representing a netlink group number. Each netlink family has a set of 32 multicast groups. When <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) is called on the socket, the <i>nl_groups</i> field in the <i>sockaddr_nl</i> should be set to a bit mask of the groups which it wishes to listen to. The default value for this field is zero which means that no multicasts will be received. A socket may multicast messages to any of the multicast groups by setting <i>nl_groups</i> to a bit mask of the groups it wishes to send to when it calls <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) or does a <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2). Only processes with an effective UID of 0 or the <b>CAP_NET_ADMIN</b> capability may send or listen to a netlink multicast group. Since Linux 2.6.13, messages can't be broadcast to multiple groups. Any replies to a message received for a multicast group should be sent back to the sending PID and the multicast group. Some Linux kernel subsystems may additionally allow other users to send and/or receive messages. As at Linux 3.0, the <b>NETLINK_KOBJECT_UEVENT</b>, <b>NETLINK_GENERIC</b>, <b>NETLINK_ROUTE</b>, and <b>NETLINK_SELINUX</b> groups allow other users to receive messages. No groups allow other users to send messages.</p> <h3>Socket options</h3>
<p>To set or get a netlink socket option, call <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) to read or <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) to write the option with the option level argument set to <b>SOL_NETLINK</b>. Unless otherwise noted, <i>optval</i> is a pointer to an <i>int</i>.</p>
<dl> 
<dt><b>NETLINK_PKTINFO</b> (since Linux 2.6.14)</dt> 
<dd>Enable <b>nl_pktinfo</b> control messages for received packets to get the extended destination group number.</dd> 
<dt><b>NETLINK_ADD_MEMBERSHIP</b></dt> 
<dd></dd> 
<dt><b>NETLINK_DROP_MEMBERSHIP</b> (since Linux 2.6.14)</dt> 
<dd>Join/leave a group specified by <i>optval</i>.</dd> 
<dt><b>NETLINK_LIST_MEMBERSHIPS</b> (since Linux 4.2)</dt> 
<dd>Retrieve all groups a socket is a member of. <i>optval</i> is a pointer to <b>__u32</b> and <i>optlen</i> is the size of the array. The array is filled with the full membership set of the socket, and the required array size is returned in <i>optlen</i>.</dd> 
<dt><b>NETLINK_BROADCAST_ERROR</b> (since Linux 2.6.30)</dt> 
<dd>When not set, <b>netlink_broadcast()</b> only reports <b>ESRCH</b> errors and silently ignore <b>ENOBUFS</b> errors.</dd> 
<dt><b>NETLINK_NO_ENOBUFS</b> (since Linux 2.6.30)</dt> 
<dd>This flag can be used by unicast and broadcast listeners to avoid receiving <b>ENOBUFS</b> errors.</dd> 
<dt><b>NETLINK_LISTEN_ALL_NSID</b> (since Linux 4.2)</dt> 
<dd>When set, this socket will receive netlink notifications from all network namespaces that have an <i>nsid</i> assigned into the network namespace where the socket has been opened. The <i>nsid</i> is sent to user space via an ancillary data.</dd> 
<dt><b>NETLINK_CAP_ACK</b> (since Linux 4.3)</dt> 
<dd>The kernel may fail to allocate the necessary room for the acknowledgement message back to user space. This option trims off the payload of the original netlink message. The netlink message header is still included, so the user can guess from the sequence number which message triggered the acknowledgement.</dd>
</dl> <h2>VERSIONS</h2>
<p>The socket interface to netlink first appeared Linux 2.2.</p>
<p>Linux 2.0 supported a more primitive device-based netlink interface (which is still available as a compatibility option). This obsolete interface is not described here.</p> <h2>NOTES</h2>
<p>It is often better to use netlink via <i>libnetlink</i> or <i>libnl</i> than via the low-level kernel interface.</p> <h2>BUGS</h2>
<p>This manual page is not complete.</p> <h2>EXAMPLES</h2>
<p>The following example creates a <b>NETLINK_ROUTE</b> netlink socket which will listen to the <b>RTMGRP_LINK</b> (network interface create/delete/up/down events) and <b>RTMGRP_IPV4_IFADDR</b> (IPv4 addresses add/delete events) multicast groups.</p>

<pre>struct sockaddr_nl sa;
memset(&amp;sa, 0, sizeof(sa));
sa.nl_family = AF_NETLINK;
sa.nl_groups = RTMGRP_LINK | RTMGRP_IPV4_IFADDR;
fd = socket(AF_NETLINK, SOCK_RAW, NETLINK_ROUTE);
bind(fd, (struct sockaddr *) &amp;sa, sizeof(sa));
</pre><p>The next example demonstrates how to send a netlink message to the kernel (pid 0). Note that the application must take care of message sequence numbers in order to reliably track acknowledgements.</p>

<pre>struct nlmsghdr *nh;    /* The nlmsghdr with payload to send */
struct sockaddr_nl sa;
struct iovec iov = { nh, nh-&gt;nlmsg_len };
struct msghdr msg;
msg = { &amp;sa, sizeof(sa), &amp;iov, 1, NULL, 0, 0 };
memset(&amp;sa, 0, sizeof(sa));
sa.nl_family = AF_NETLINK;
nh-&gt;nlmsg_pid = 0;
nh-&gt;nlmsg_seq = ++sequence_number;
/* Request an ack from kernel by setting NLM_F_ACK */
nh-&gt;nlmsg_flags |= NLM_F_ACK;
sendmsg(fd, &amp;msg, 0);
</pre><p>And the last example is about reading netlink message.</p>

<pre>int size;
/* 8192 to avoid message truncation on platforms with
   page size &gt; 4096 */
struct nlmsghdr buf[8192/sizeof(struct nlmsghdr)];
struct iovec iov = { buf, sizeof(buf) };
struct sockaddr_nl sa;
struct msghdr msg;
struct nlmsghdr *nh;
msg = { &amp;sa, sizeof(sa), &amp;iov, 1, NULL, 0, 0 };
size = recvmsg(fd, &amp;msg, 0);
for (nh = (struct nlmsghdr *) buf; NLMSG_OK (nh, size);
     nh = NLMSG_NEXT (nh, size)) {
    /* The end of multipart message */
    if (nh-&gt;nlmsg_type == NLMSG_DONE)
        return;
    if (nh-&gt;nlmsg_type == NLMSG_ERROR)
        /* Do some error handling */
    ...
    /* Continue with parsing payload */
    ...
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/3-netlink/">netlink</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-rtnetlink/">rtnetlink</a></b>(7), <b><a href="/docs/linux/man/7-sock_diag/">sock_diag</a></b>(7)</p>
<p><a href="ftp://ftp.inr.ac.ru/ip-routing/iproute2*">information about libnetlink</a></p>
<p><a href="http://www.infradead.org/~tgr/libnl/">information about libnl</a></p>
<p>RFC 3549 &quot;Linux Netlink as an IP Services Protocol&quot;</p>
