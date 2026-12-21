---
title: "sock_diag(7)"
name: "sock_diag"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sock_diag/"
description: "sock_diag – obtaining information about sockets"
---

<p>sock_diag – obtaining information about sockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;linux/sock_diag.h&gt;
#include &lt;linux/unix_diag.h&gt; /* for UNIX domain sockets */
#include &lt;linux/inet_diag.h&gt; /* for IPv4 and IPv6 sockets */
diag_socket = socket(AF_NETLINK, socket_type, NETLINK_SOCK_DIAG);</code></pre><h2>DESCRIPTION</h2>
<p>The sock_diag netlink subsystem provides a mechanism for obtaining information about sockets of various address families from the kernel. This subsystem can be used to obtain information about individual sockets or request a list of sockets.</p>
<p>In the request, the caller can specify additional information it would like to obtain about the socket, for example, memory information or information specific to the address family.</p>
<p>When requesting a list of sockets, the caller can specify filters that would be applied by the kernel to select a subset of sockets to report. For now, there is only the ability to filter sockets by state (connected, listening, and so on.)</p>
<p>Note that sock_diag reports only those sockets that have a name; that is, either sockets bound explicitly with <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) or sockets that were automatically bound to an address (e.g., by <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2)). This is the same set of sockets that is available via <i>/proc/net/unix</i>, <i>/proc/net/tcp</i>, <i>/proc/net/udp</i>, and so on.</p> <h3>Request</h3>
<p>The request starts with a <i>struct nlmsghdr</i> header described in <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7) with <i>nlmsg_type</i> field set to <b>SOCK_DIAG_BY_FAMILY</b>. It is followed by a header specific to the address family that starts with a common part shared by all address families:</p>

<pre>struct sock_diag_req {
    __u8 sdiag_family;
    __u8 sdiag_protocol;
};
</pre><p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>sdiag_family</i></dt> 
<dd>An address family. It should be set to the appropriate <b>AF_*</b> constant.</dd> 
<dt><i>sdiag_protocol</i></dt> 
<dd>Depends on <i>sdiag_family</i>. It should be set to the appropriate <b>IPPROTO_*</b> constant for <b>AF_INET</b> and <b>AF_INET6</b>, and to 0 otherwise.</dd>
</dl>
<p>If the <i>nlmsg_flags</i> field of the <i>struct nlmsghdr</i> header has the <b>NLM_F_DUMP</b> flag set, it means that a list of sockets is being requested; otherwise it is a query about an individual socket.</p> <h3>Response</h3>
<p>The response starts with a <i>struct nlmsghdr</i> header and is followed by an array of objects specific to the address family. The array is to be accessed with the standard <b>NLMSG_*</b> macros from the <b><a href="/docs/linux/man/3-netlink/">netlink</a></b>(3) API.</p>
<p>Each object is the NLA (netlink attributes) list that is to be accessed with the <b>RTA_*</b> macros from <b><a href="/docs/linux/man/3-rtnetlink/">rtnetlink</a></b>(3) API.</p> <h3>UNIX domain sockets</h3>
<p>For UNIX domain sockets the request is represented in the following structure:</p>

<pre>struct unix_diag_req {
    __u8    sdiag_family;
    __u8    sdiag_protocol;
    __u16   pad;
    __u32   udiag_states;
    __u32   udiag_ino;
    __u32   udiag_show;
    __u32   udiag_cookie[2];
};
</pre><p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>sdiag_family</i></dt> 
<dd>The address family; it should be set to <b>AF_UNIX</b>.</dd>
</dl>
<p><i>sdiag_protocol</i></p>
<dl> 
<dt><i>pad</i></dt> 
<dd>These fields should be set to 0.</dd> 
<dt><i>udiag_states</i></dt> 
<dd>This is a bit mask that defines a filter of sockets states. Only those sockets whose states are in this mask will be reported. Ignored when querying for an individual socket. Supported values are:</dd>
</dl>

<p>1 &lt;&lt; <b>TCP_ESTABLISHED</b></p><p>1 &lt;&lt; <b>TCP_LISTEN</b></p> <dl> 
<dt><i>udiag_ino</i></dt> 
<dd>This is an inode number when querying for an individual socket. Ignored when querying for a list of sockets.</dd> 
<dt><i>udiag_show</i></dt> 
<dd>This is a set of flags defining what kind of information to report. Each requested kind of information is reported back as a netlink attribute as described below:</dd>
</dl> <dl> 
<dt><b>UDIAG_SHOW_NAME</b></dt> 
<dd>The attribute reported in answer to this request is <b>UNIX_DIAG_NAME</b>. The payload associated with this attribute is the pathname to which the socket was bound (a sequence of bytes up to <b>UNIX_PATH_MAX</b> size).</dd> 
<dt><b>UDIAG_SHOW_VFS</b></dt> 
<dd>The attribute reported in answer to this request is <b>UNIX_DIAG_VFS</b>. The payload associated with this attribute is represented in the following structure:</dd>
<dd><pre>struct unix_diag_vfs {
    __u32 udiag_vfs_dev;
    __u32 udiag_vfs_ino;
};
    </pre> </dd> 
 
<dd>The fields of this structure are as follows:</dd></dl> <dl> 
<dt><i>udiag_vfs_dev</i></dt> 
<dd>The device number of the corresponding on-disk socket inode.</dd> 
<dt><i>udiag_vfs_ino</i></dt> 
<dd>The inode number of the corresponding on-disk socket inode.</dd>
</dl> <dl> 
<dt><b>UDIAG_SHOW_PEER</b></dt> 
<dd>The attribute reported in answer to this request is <b>UNIX_DIAG_PEER</b>. The payload associated with this attribute is a __u32 value which is the peer's inode number. This attribute is reported for connected sockets only.</dd> 
<dt><b>UDIAG_SHOW_ICONS</b></dt> 
<dd>The attribute reported in answer to this request is <b>UNIX_DIAG_ICONS</b>. The payload associated with this attribute is an array of __u32 values which are inode numbers of sockets that has passed the <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) call, but hasn't been processed with <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2) yet. This attribute is reported for listening sockets only.</dd> 
<dt><b>UDIAG_SHOW_RQLEN</b></dt> 
<dd>The attribute reported in answer to this request is <b>UNIX_DIAG_RQLEN</b>. The payload associated with this attribute is represented in the following structure:</dd>
<dd><pre>struct unix_diag_rqlen {
    __u32 udiag_rqueue;
    __u32 udiag_wqueue;
};
    </pre> </dd> 
 
<dd>The fields of this structure are as follows:</dd></dl> <dl> 
<dt><i>udiag_rqueue</i></dt> 
<dd>For listening sockets: the number of pending connections. The size of the array associated with the <b>UNIX_DIAG_ICONS</b> response attribute is equal to this value.</dd>
<dd>For established sockets: the amount of data in incoming queue.</dd></dl>
<dl> 
<dt><i>udiag_wqueue</i></dt> 
<dd>For listening sockets: the backlog size which equals to the value passed as the second argument to <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2).</dd>
<dd>For established sockets: the amount of memory available for sending.</dd></dl> <dl> 
<dt><b>UDIAG_SHOW_MEMINFO</b></dt> 
<dd>The attribute reported in answer to this request is <b>UNIX_DIAG_MEMINFO</b>. The payload associated with this attribute is an array of __u32 values described below in the subsection &quot;Socket memory information&quot;.</dd>
</dl>
<p>The following attributes are reported back without any specific request:</p>
<dl> 
<dt><b>UNIX_DIAG_SHUTDOWN</b></dt> 
<dd>The payload associated with this attribute is __u8 value which represents bits of <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2) state.</dd>
</dl> <dl> 
<dt><i>udiag_cookie</i></dt> 
<dd>This is an array of opaque identifiers that could be used along with <i>udiag_ino</i> to specify an individual socket. It is ignored when querying for a list of sockets, as well as when all its elements are set to -1.</dd>
</dl>
<p>The response to a query for UNIX domain sockets is represented as an array of</p>

<pre>struct unix_diag_msg {
    __u8    udiag_family;
    __u8    udiag_type;
    __u8    udiag_state;
    __u8    pad;
    __u32   udiag_ino;
    __u32   udiag_cookie[2];
};
</pre><p>followed by netlink attributes.</p>
<p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>udiag_family</i></dt> 
<dd>This field has the same meaning as in <i>struct unix_diag_req</i>.</dd> 
<dt><i>udiag_type</i></dt> 
<dd>This is set to one of <b>SOCK_PACKET</b>, <b>SOCK_STREAM</b>, or <b>SOCK_SEQPACKET</b>.</dd> 
<dt><i>udiag_state</i></dt> 
<dd>This is set to one of <b>TCP_LISTEN</b> or <b>TCP_ESTABLISHED</b>.</dd> 
<dt><i>pad</i></dt> 
<dd>This field is set to 0.</dd> 
<dt><i>udiag_ino</i></dt> 
<dd>This is the socket inode number.</dd> 
<dt><i>udiag_cookie</i></dt> 
<dd>This is an array of opaque identifiers that could be used in subsequent queries.</dd>
</dl> <h3>IPv4 and IPv6 sockets</h3>
<p>For IPv4 and IPv6 sockets, the request is represented in the following structure:</p>

<pre>struct inet_diag_req_v2 {
    __u8    sdiag_family;
    __u8    sdiag_protocol;
    __u8    idiag_ext;
    __u8    pad;
    __u32   idiag_states;
    struct inet_diag_sockid id;
};
</pre><p>where <i>struct inet_diag_sockid</i> is defined as follows:</p>

<pre>struct inet_diag_sockid {
    __be16  idiag_sport;
    __be16  idiag_dport;
    __be32  idiag_src[4];
    __be32  idiag_dst[4];
    __u32   idiag_if;
    __u32   idiag_cookie[2];
};
</pre><p>The fields of <i>struct inet_diag_req_v2</i> are as follows:</p>
<dl> 
<dt><i>sdiag_family</i></dt> 
<dd>This should be set to either <b>AF_INET</b> or <b>AF_INET6</b> for IPv4 or IPv6 sockets respectively.</dd> 
<dt><i>sdiag_protocol</i></dt> 
<dd>This should be set to one of <b>IPPROTO_TCP</b>, <b>IPPROTO_UDP</b>, or <b>IPPROTO_UDPLITE</b>.</dd> 
<dt><i>idiag_ext</i></dt> 
<dd>This is a set of flags defining what kind of extended information to report. Each requested kind of information is reported back as a netlink attribute as described below:</dd>
</dl> <dl> 
<dt><b>INET_DIAG_TOS</b></dt> 
<dd>The payload associated with this attribute is a __u8 value which is the TOS of the socket.</dd> 
<dt><b>INET_DIAG_TCLASS</b></dt> 
<dd>The payload associated with this attribute is a __u8 value which is the TClass of the socket. IPv6 sockets only. For LISTEN and CLOSE sockets, this is followed by <b>INET_DIAG_SKV6ONLY</b> attribute with associated __u8 payload value meaning whether the socket is IPv6-only or not.</dd> 
<dt><b>INET_DIAG_MEMINFO</b></dt> 
<dd>The payload associated with this attribute is represented in the following structure:</dd>
<dd><pre>struct inet_diag_meminfo {
    __u32 idiag_rmem;
    __u32 idiag_wmem;
    __u32 idiag_fmem;
    __u32 idiag_tmem;
};
    </pre> </dd> 
 
<dd>The fields of this structure are as follows:</dd></dl> <dl> 
<dt><i>idiag_rmem</i></dt> 
<dd>The amount of data in the receive queue.</dd> 
<dt><i>idiag_wmem</i></dt> 
<dd>The amount of data that is queued by TCP but not yet sent.</dd> 
<dt><i>idiag_fmem</i></dt> 
<dd>The amount of memory scheduled for future use (TCP only).</dd> 
<dt><i>idiag_tmem</i></dt> 
<dd>The amount of data in send queue.</dd>
</dl> <dl> 
<dt><b>INET_DIAG_SKMEMINFO</b></dt> 
<dd>The payload associated with this attribute is an array of __u32 values described below in the subsection &quot;Socket memory information&quot;.</dd> 
<dt><b>INET_DIAG_INFO</b></dt> 
<dd>The payload associated with this attribute is specific to the address family. For TCP sockets, it is an object of type <i>struct tcp_info</i>.</dd> 
<dt><b>INET_DIAG_CONG</b></dt> 
<dd>The payload associated with this attribute is a string that describes the congestion control algorithm used. For TCP sockets only.</dd>
</dl> <dl> 
<dt><i>pad</i></dt> 
<dd>This should be set to 0.</dd> 
<dt><i>idiag_states</i></dt> 
<dd>This is a bit mask that defines a filter of socket states. Only those sockets whose states are in this mask will be reported. Ignored when querying for an individual socket.</dd> 
<dt><i>id</i></dt> 
<dd>This is a socket ID object that is used in dump requests, in queries about individual sockets, and is reported back in each response. Unlike UNIX domain sockets, IPv4 and IPv6 sockets are identified using addresses and ports. All values are in network byte order.</dd>
</dl>
<p>The fields of <i>struct inet_diag_sockid</i> are as follows:</p>
<dl> 
<dt><i>idiag_sport</i></dt> 
<dd>The source port.</dd> 
<dt><i>idiag_dport</i></dt> 
<dd>The destination port.</dd> 
<dt><i>idiag_src</i></dt> 
<dd>The source address.</dd> 
<dt><i>idiag_dst</i></dt> 
<dd>The destination address.</dd> 
<dt><i>idiag_if</i></dt> 
<dd>The interface number the socket is bound to.</dd> 
<dt><i>idiag_cookie</i></dt> 
<dd>This is an array of opaque identifiers that could be used along with other fields of this structure to specify an individual socket. It is ignored when querying for a list of sockets, as well as when all its elements are set to -1.</dd>
</dl>
<p>The response to a query for IPv4 or IPv6 sockets is represented as an array of</p>

<pre>struct inet_diag_msg {
    __u8    idiag_family;
    __u8    idiag_state;
    __u8    idiag_timer;
    __u8    idiag_retrans;
    struct inet_diag_sockid id;
    __u32   idiag_expires;
    __u32   idiag_rqueue;
    __u32   idiag_wqueue;
    __u32   idiag_uid;
    __u32   idiag_inode;
};
</pre><p>followed by netlink attributes.</p>
<p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>idiag_family</i></dt> 
<dd>This is the same field as in <i>struct inet_diag_req_v2</i>.</dd> 
<dt><i>idiag_state</i></dt> 
<dd>This denotes socket state as in <i>struct inet_diag_req_v2</i>.</dd> 
<dt><i>idiag_timer</i></dt> 
<dd>For TCP sockets, this field describes the type of timer that is currently active for the socket. It is set to one of the following constants:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>no timer is active</dd> 
<dt><b>1</b></dt> 
<dd>a retransmit timer</dd> 
<dt><b>2</b></dt> 
<dd>a keep-alive timer</dd> 
<dt><b>3</b></dt> 
<dd>a TIME_WAIT timer</dd> 
<dt><b>4</b></dt> 
<dd>a zero window probe timer</dd>
<dd>For non-TCP sockets, this field is set to 0.</dd></dl>
<dl> 
<dt><i>idiag_retrans</i></dt> 
<dd>For <i>idiag_timer</i> values 1, 2, and 4, this field contains the number of retransmits. For other <i>idiag_timer</i> values, this field is set to 0.</dd> 
<dt><i>idiag_expires</i></dt> 
<dd>For TCP sockets that have an active timer, this field describes its expiration time in milliseconds. For other sockets, this field is set to 0.</dd> 
<dt><i>idiag_rqueue</i></dt> 
<dd>For listening sockets: the number of pending connections.</dd>
<dd>For other sockets: the amount of data in the incoming queue.</dd></dl>
<dl> 
<dt><i>idiag_wqueue</i></dt> 
<dd>For listening sockets: the backlog size.</dd>
<dd>For other sockets: the amount of memory available for sending.</dd></dl>
<dl> 
<dt><i>idiag_uid</i></dt> 
<dd>This is the socket owner UID.</dd> 
<dt><i>idiag_inode</i></dt> 
<dd>This is the socket inode number.</dd>
</dl> <h3>Socket memory information</h3>
<p>The payload associated with <b>UNIX_DIAG_MEMINFO</b> and <b>INET_DIAG_SKMEMINFO</b> netlink attributes is an array of the following __u32 values:</p>
<dl> 
<dt><b>SK_MEMINFO_RMEM_ALLOC</b></dt> 
<dd>The amount of data in receive queue.</dd> 
<dt><b>SK_MEMINFO_RCVBUF</b></dt> 
<dd>The receive socket buffer as set by <b>SO_RCVBUF</b>.</dd> 
<dt><b>SK_MEMINFO_WMEM_ALLOC</b></dt> 
<dd>The amount of data in send queue.</dd> 
<dt><b>SK_MEMINFO_SNDBUF</b></dt> 
<dd>The send socket buffer as set by <b>SO_SNDBUF</b>.</dd> 
<dt><b>SK_MEMINFO_FWD_ALLOC</b></dt> 
<dd>The amount of memory scheduled for future use (TCP only).</dd> 
<dt><b>SK_MEMINFO_WMEM_QUEUED</b></dt> 
<dd>The amount of data queued by TCP, but not yet sent.</dd> 
<dt><b>SK_MEMINFO_OPTMEM</b></dt> 
<dd>The amount of memory allocated for the socket's service needs (e.g., socket filter).</dd> 
<dt><b>SK_MEMINFO_BACKLOG</b></dt> 
<dd>The amount of packets in the backlog (not yet processed).</dd>
</dl> <h2>VERSIONS</h2>
<p><b>NETLINK_INET_DIAG</b> was introduced in Linux 2.6.14 and supported <b>AF_INET</b> and <b>AF_INET6</b> sockets only. In Linux 3.3, it was renamed to <b>NETLINK_SOCK_DIAG</b> and extended to support <b>AF_UNIX</b> sockets.</p>
<p><b>UNIX_DIAG_MEMINFO</b> and <b>INET_DIAG_SKMEMINFO</b> were introduced in Linux 3.6.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>EXAMPLES</h2>
<p>The following example program prints inode number, peer's inode number, and name of all UNIX domain sockets in the current namespace.</p>

<pre>#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;unistd.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/un.h&gt;
#include &lt;linux/netlink.h&gt;
#include &lt;linux/rtnetlink.h&gt;
#include &lt;linux/sock_diag.h&gt;
#include &lt;linux/unix_diag.h&gt;
static int
send_query(int fd)
{
    struct sockaddr_nl nladdr = {
        .nl_family = AF_NETLINK
    };
    struct
    {
        struct nlmsghdr nlh;
        struct unix_diag_req udr;
    } req = {
        .nlh = {
            .nlmsg_len = sizeof(req),
            .nlmsg_type = SOCK_DIAG_BY_FAMILY,
            .nlmsg_flags = NLM_F_REQUEST | NLM_F_DUMP
        },
        .udr = {
            .sdiag_family = AF_UNIX,
            .udiag_states = -1,
            .udiag_show = UDIAG_SHOW_NAME | UDIAG_SHOW_PEER
        }
    };
    struct iovec iov = {
        .iov_base = &amp;req,
        .iov_len = sizeof(req)
    };
    struct msghdr msg = {
        .msg_name = &amp;nladdr,
        .msg_namelen = sizeof(nladdr),
        .msg_iov = &amp;iov,
        .msg_iovlen = 1
    };
    for (;;) {
        if (sendmsg(fd, &amp;msg, 0) &lt; 0) {
            if (errno == EINTR)
                continue;
            perror(&quot;sendmsg&quot;);
            return -1;
        }
        return 0;
    }
}
static int
print_diag(const struct unix_diag_msg *diag, unsigned int size)
{
    if (size &lt; NLMSG_LENGTH(sizeof(*diag))) {
        fputs(&quot;short response\n&quot;, stderr);
        return -1;
    }
    if (diag-&gt;udiag_family != AF_UNIX) {
        fprintf(stderr, &quot;unexpected family %u\n&quot;, diag-&gt;udiag_family);
        return -1;
    }
    unsigned int rta_len = size - NLMSG_LENGTH(sizeof(*diag));
    unsigned int peer = 0;
    size_t path_len = 0;
    char path[sizeof(((struct sockaddr_un *) 0)-&gt;sun_path) + 1];
    for (struct rtattr *attr = (struct rtattr *) (diag + 1);
             RTA_OK(attr, rta_len); attr = RTA_NEXT(attr, rta_len)) {
        switch (attr-&gt;rta_type) {
        case UNIX_DIAG_NAME:
            if (!path_len) {
                path_len = RTA_PAYLOAD(attr);
                if (path_len &gt; sizeof(path) - 1)
                    path_len = sizeof(path) - 1;
                memcpy(path, RTA_DATA(attr), path_len);
                path[path_len] = '\0';
            }
            break;
        case UNIX_DIAG_PEER:
            if (RTA_PAYLOAD(attr) &gt;= sizeof(peer))
                peer = *(unsigned int *) RTA_DATA(attr);
            break;
        }
    }
    printf(&quot;inode=%u&quot;, diag-&gt;udiag_ino);
    if (peer)
        printf(&quot;, peer=%u&quot;, peer);
    if (path_len)
        printf(&quot;, name=%s%s&quot;, *path ? &quot;&quot; : &quot;@&quot;,
                *path ? path : path + 1);
    putchar('\n');
    return 0;
}
static int
receive_responses(int fd)
{
    long buf[8192 / sizeof(long)];
    struct sockaddr_nl nladdr;
    struct iovec iov = {
        .iov_base = buf,
        .iov_len = sizeof(buf)
    };
    int flags = 0;
    for (;;) {
        struct msghdr msg = {
            .msg_name = &amp;nladdr,
            .msg_namelen = sizeof(nladdr),
            .msg_iov = &amp;iov,
            .msg_iovlen = 1
        };
        ssize_t ret = recvmsg(fd, &amp;msg, flags);
        if (ret &lt; 0) {
            if (errno == EINTR)
                continue;
            perror(&quot;recvmsg&quot;);
            return -1;
        }
        if (ret == 0)
            return 0;
        if (nladdr.nl_family != AF_NETLINK) {
            fputs(&quot;!AF_NETLINK\n&quot;, stderr);
            return -1;
        }
        const struct nlmsghdr *h = (struct nlmsghdr *) buf;
        if (!NLMSG_OK(h, ret)) {
            fputs(&quot;!NLMSG_OK\n&quot;, stderr);
            return -1;
        }
        for (; NLMSG_OK(h, ret); h = NLMSG_NEXT(h, ret)) {
            if (h-&gt;nlmsg_type == NLMSG_DONE)
                return 0;
            if (h-&gt;nlmsg_type == NLMSG_ERROR) {
                const struct nlmsgerr *err = NLMSG_DATA(h);
                if (h-&gt;nlmsg_len &lt; NLMSG_LENGTH(sizeof(*err))) {
                    fputs(&quot;NLMSG_ERROR\n&quot;, stderr);
                } else {
                    errno = -err-&gt;error;
                    perror(&quot;NLMSG_ERROR&quot;);
                }
                return -1;
            }
            if (h-&gt;nlmsg_type != SOCK_DIAG_BY_FAMILY) {
                fprintf(stderr, &quot;unexpected nlmsg_type %u\n&quot;,
                        (unsigned) h-&gt;nlmsg_type);
                return -1;
            }
            if (print_diag(NLMSG_DATA(h), h-&gt;nlmsg_len))
                return -1;
        }
    }
}
int
main(void)
{
    int fd = socket(AF_NETLINK, SOCK_RAW, NETLINK_SOCK_DIAG);
    if (fd &lt; 0) {
        perror(&quot;socket&quot;);
        return 1;
    }
    int ret = send_query(fd) || receive_responses(fd);
    close(fd);
    return ret;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-netlink/">netlink</a></b>(3), <b><a href="/docs/linux/man/3-rtnetlink/">rtnetlink</a></b>(3), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)</p>
