---
title: "netlink(3)"
name: "netlink"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netlink/"
description: "netlink – Netlink macros"
---

<p>netlink – Netlink macros</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/types.h&gt;
#include &lt;linux/netlink.h&gt;
int NLMSG_ALIGN(size_t size);
int NLMSG_LENGTH(size_t size);
int NLMSG_SPACE(size_t size);
void *NLMSG_DATA(struct nlmsghdr *nlh);
struct nlmsghdr *NLMSG_NEXT(struct nlmsghdr *nlh, int size);
int NLMSG_OK(struct nlmsghdr *nlh, int size);
int NLMSG_PAYLOAD(struct nlmsghdr *nlh, int size);</code></pre><h2>DESCRIPTION</h2>
<p><i>&lt;linux/netlink.h&gt;</i> defines several standard macros to access or create a netlink datagram. They are similar in spirit to the macros defined in <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3) for auxiliary data. The buffer passed to and from a netlink socket should be accessed using only these macros.</p>
<dl> 
<dt><b>NLMSG_ALIGN</b>()</dt> 
<dd>Round the size of a netlink message up to align it properly.</dd> 
<dt><b>NLMSG_LENGTH</b>()</dt> 
<dd>Given the payload size, <i>size</i>, this macro returns the aligned size to store in the <i>nlmsg_len</i> field of the <i>nlmsghdr</i>.</dd> 
<dt><b>NLMSG_SPACE</b>()</dt> 
<dd>Return the number of bytes that a netlink message with payload of <i>size</i> would occupy.</dd> 
<dt><b>NLMSG_DATA</b>()</dt> 
<dd>Return a pointer to the payload associated with the passed <i>nlmsghdr</i>.</dd> 
<dt><b>NLMSG_NEXT</b>()</dt> 
<dd>Get the next <i>nlmsghdr</i> in a multipart message. The caller must check if the current <i>nlmsghdr</i> didn't have the <b>NLMSG_DONE</b> set—this function doesn't return NULL on end. The <i>size</i> argument is an lvalue containing the remaining size of the message buffer. This macro decrements it by the size of the message header.</dd> 
<dt><b>NLMSG_OK</b>()</dt> 
<dd>Return true if the netlink message is not truncated and is in a form suitable for parsing.</dd> 
<dt><b>NLMSG_PAYLOAD</b>()</dt> 
<dd>Return the size of the payload associated with the <i>nlmsghdr</i>.</dd>
</dl> <h2>VERSIONS</h2>
<p>It is often better to use netlink via <i>libnetlink</i> than via the low-level kernel interface.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnetlink/">libnetlink</a></b>(3), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7)</p>
