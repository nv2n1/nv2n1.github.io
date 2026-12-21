---
title: "rtnetlink(3)"
name: "rtnetlink"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtnetlink/"
description: "rtnetlink – macros to manipulate rtnetlink messages"
---

<p>rtnetlink – macros to manipulate rtnetlink messages</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/types.h&gt;
#include &lt;linux/netlink.h&gt;
#include &lt;linux/rtnetlink.h&gt;
#include &lt;sys/socket.h&gt;
rtnetlink_socket = socket(AF_NETLINK, int socket_type, NETLINK_ROUTE);
int RTA_OK(struct rtattr *rta, int size);
void *RTA_DATA(struct rtattr *rta);
unsigned int RTA_PAYLOAD(struct rtattr *rta);
struct rtattr *RTA_NEXT(struct rtattr *rta, unsigned int size);
unsigned int RTA_LENGTH(unsigned int size);
unsigned int RTA_SPACE(unsigned int size);</code></pre><h2>DESCRIPTION</h2>
<p>All <b><a href="/docs/linux/man/7-rtnetlink/">rtnetlink</a></b>(7) messages consist of a <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7) message header and appended attributes. The attributes should be manipulated only using the macros provided here.</p>
<p><b>RTA_OK(</b><i>rta</i><b>, </b><i>size</i><b>)</b> returns true if <i>rta</i> points to a valid routing attribute; <i>size</i> is the running size of the attribute buffer. When not true then you must assume there are no more attributes in the message, even if <i>size</i> is nonzero.</p>
<p><b>RTA_DATA(</b><i>rta</i><b>)</b> returns a pointer to the start of this attribute's data.</p>
<p><b>RTA_PAYLOAD(</b><i>rta</i><b>)</b> returns the size of this attribute's data.</p>
<p><b>RTA_NEXT(</b><i>rta</i><b>, </b><i>size</i><b>)</b> gets the next attribute after <i>rta</i>. Calling this macro will update <i>size</i>. You should use <b>RTA_OK</b> to check the validity of the returned pointer.</p>
<p><b>RTA_LENGTH(</b><i>size</i><b>)</b> returns the size which is required for <i>size</i> bytes of data plus the header.</p>
<p><b>RTA_SPACE(</b><i>size</i><b>)</b> returns the amount of space which will be needed in a message with <i>size</i> bytes of data.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>BUGS</h2>
<p>This manual page is incomplete.</p> <h2>EXAMPLES</h2>
<p>Creating a rtnetlink message to set the MTU of a device:</p>

<pre>#include &lt;linux/rtnetlink.h&gt;
...
struct {
    struct nlmsghdr  nh;
    struct ifinfomsg if;
    char             attrbuf[512];
} req;
struct rtattr *rta;
unsigned int mtu = 1000;
int rtnetlink_sk = socket(AF_NETLINK, SOCK_DGRAM, NETLINK_ROUTE);
memset(&amp;req, 0, sizeof(req));
req.nh.nlmsg_len = NLMSG_LENGTH(sizeof(req.if));
req.nh.nlmsg_flags = NLM_F_REQUEST;
req.nh.nlmsg_type = RTM_NEWLINK;
req.if.ifi_family = AF_UNSPEC;
req.if.ifi_index = INTERFACE_INDEX;
req.if.ifi_change = 0xffffffff; /* ??? */
rta = (struct rtattr *) ((char *) &amp;req +
                         NLMSG_ALIGN(req.nh.nlmsg_len));
rta-&gt;rta_type = IFLA_MTU;
rta-&gt;rta_len = RTA_LENGTH(sizeof(mtu));
req.nh.nlmsg_len = NLMSG_ALIGN(req.nh.nlmsg_len) +
                              RTA_LENGTH(sizeof(mtu));
memcpy(RTA_DATA(rta), &amp;mtu, sizeof(mtu));
send(rtnetlink_sk, &amp;req, req.nh.nlmsg_len, 0);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-netlink/">netlink</a></b>(3), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7), <b><a href="/docs/linux/man/7-rtnetlink/">rtnetlink</a></b>(7)</p>
