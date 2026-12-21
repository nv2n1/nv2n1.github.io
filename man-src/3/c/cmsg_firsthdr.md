---
title: "cmsg_firsthdr(3)"
name: "cmsg_firsthdr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmsg_firsthdr/"
description: "CMSG_ALIGN, CMSG_SPACE, CMSG_NXTHDR, CMSG_FIRSTHDR – access ancillary data"
---

<p>CMSG_ALIGN, CMSG_SPACE, CMSG_NXTHDR, CMSG_FIRSTHDR – access ancillary data</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
struct cmsghdr *CMSG_FIRSTHDR(struct msghdr *msgh);
struct cmsghdr *CMSG_NXTHDR(struct msghdr *msgh,
                            struct cmsghdr *cmsg);
size_t CMSG_ALIGN(size_t length);
size_t CMSG_SPACE(size_t length);
size_t CMSG_LEN(size_t length);
unsigned char *CMSG_DATA(struct cmsghdr *cmsg);</code></pre><h2>DESCRIPTION</h2>
<p>These macros are used to create and access control messages (also called ancillary data) that are not a part of the socket payload. This control information may include the interface the packet was received on, various rarely used header fields, an extended error description, a set of file descriptors, or UNIX credentials. For instance, control messages can be used to send additional header fields such as IP options. Ancillary data is sent by calling <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) and received by calling <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2). See their manual pages for more information.</p>
<p>Ancillary data is a sequence of <i>cmsghdr</i> structures with appended data. See the specific protocol man pages for the available control message types. The maximum ancillary buffer size allowed per socket can be set using <i>/proc/sys/net/core/optmem_max</i>; see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<p>The <i>cmsghdr</i> structure is defined as follows:</p>

<pre>struct cmsghdr {
    size_t cmsg_len;    /* Data byte count, including header
                           (type is socklen_t in POSIX) */
    int    cmsg_level;  /* Originating protocol */
    int    cmsg_type;   /* Protocol-specific type */
/* followed by
   unsigned char cmsg_data[]; */
};
</pre><p>The sequence of <i>cmsghdr</i> structures should never be accessed directly. Instead, use only the following macros:</p>
<dl> 
<dt><b>CMSG_FIRSTHDR</b>()</dt> 
<dd>returns a pointer to the first <i>cmsghdr</i> in the ancillary data buffer associated with the passed <i>msghdr</i>. It returns NULL if there isn't enough space for a <i>cmsghdr</i> in the buffer.</dd> 
<dt><b>CMSG_NXTHDR</b>()</dt> 
<dd>returns the next valid <i>cmsghdr</i> after the passed <i>cmsghdr</i>. It returns NULL when there isn't enough space left in the buffer.</dd>
<dd>When initializing a buffer that will contain a series of <i>cmsghdr</i> structures (e.g., to be sent with <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2)), that buffer should first be zero-initialized to ensure the correct operation of <b>CMSG_NXTHDR</b>().</dd></dl>
<dl> 
<dt><b>CMSG_ALIGN</b>(),</dt> 
<dd>given a length, returns it including the required alignment. This is a constant expression.</dd> 
<dt><b>CMSG_SPACE</b>()</dt> 
<dd>returns the number of bytes an ancillary element with payload of the passed data length occupies. This is a constant expression.</dd> 
<dt><b>CMSG_DATA</b>()</dt> 
<dd>returns a pointer to the data portion of a <i>cmsghdr</i>. The pointer returned cannot be assumed to be suitably aligned for accessing arbitrary payload data types. Applications should not cast it to a pointer type matching the payload, but should instead use <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) to copy data to or from a suitably declared object.</dd> 
<dt><b>CMSG_LEN</b>()</dt> 
<dd>returns the value to store in the <i>cmsg_len</i> member of the <i>cmsghdr</i> structure, taking into account any necessary alignment. It takes the data length as an argument. This is a constant expression.</dd>
</dl>
<p>To create ancillary data, first initialize the <i>msg_controllen</i> member of the <i>msghdr</i> with the length of the control message buffer. Use <b>CMSG_FIRSTHDR</b>() on the <i>msghdr</i> to get the first control message and <b>CMSG_NXTHDR</b>() to get all subsequent ones. In each control message, initialize <i>cmsg_len</i> (with <b>CMSG_LEN</b>()), the other <i>cmsghdr</i> header fields, and the data portion using <b>CMSG_DATA</b>(). Finally, the <i>msg_controllen</i> field of the <i>msghdr</i> should be set to the sum of the <b>CMSG_SPACE</b>() of the length of all control messages in the buffer. For more information on the <i>msghdr</i>, see <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2).</p> <h2>VERSIONS</h2>
<p>For portability, ancillary data should be accessed using only the macros described here.</p>
<p>In Linux, <b>CMSG_LEN</b>(), <b>CMSG_DATA</b>(), and <b>CMSG_ALIGN</b>() are constant expressions (assuming their argument is constant), meaning that these values can be used to declare the size of global variables. This may not be portable, however.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>CMSG_FIRSTHDR</b>()</dt> 
 
<dt><b>CMSG_NXTHDR</b>()</dt> 
 
<dt><b>CMSG_DATA</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>CMSG_SPACE</b>()</dt> 
 
<dt><b>CMSG_LEN</b>()</dt> 
 
<dt><b>CMSG_ALIGN</b>()</dt> 
<dd>Linux.</dd>
</dl> <h2>HISTORY</h2>
<p>This ancillary data model conforms to the POSIX.1g draft, 4.4BSD-Lite, the IPv6 advanced API described in RFC 2292 and SUSv2.</p>
<p><b>CMSG_SPACE</b>() and <b>CMSG_LEN</b>() will be included in the next POSIX release (Issue 8).</p> <h2>EXAMPLES</h2>
<p>This code looks for the <b>IP_TTL</b> option in a received ancillary buffer:</p>

<pre>struct msghdr msgh;
struct cmsghdr *cmsg;
int received_ttl;
/* Receive auxiliary data in msgh */
for (cmsg = CMSG_FIRSTHDR(&amp;msgh); cmsg != NULL;
        cmsg = CMSG_NXTHDR(&amp;msgh, cmsg)) {
    if (cmsg-&gt;cmsg_level == IPPROTO_IP
            &amp;&amp; cmsg-&gt;cmsg_type == IP_TTL) {
        memcpy(&amp;receive_ttl, CMSG_DATA(cmsg), sizeof(received_ttl));
        break;
    }
}
if (cmsg == NULL) {
    /* Error: IP_TTL not enabled or small buffer or I/O error */
}
</pre><p>The code below passes an array of file descriptors over a UNIX domain socket using <b>SCM_RIGHTS</b>:</p>

<pre>struct msghdr msg = { 0 };
struct cmsghdr *cmsg;
int myfds[NUM_FD];  /* Contains the file descriptors to pass */
char iobuf[1];
struct iovec io = {
    .iov_base = iobuf,
    .iov_len = sizeof(iobuf)
};
union {         /* Ancillary data buffer, wrapped in a union
                   in order to ensure it is suitably aligned */
    char buf[CMSG_SPACE(sizeof(myfds))];
    struct cmsghdr align;
} u;
msg.msg_iov = &amp;io;
msg.msg_iovlen = 1;
msg.msg_control = u.buf;
msg.msg_controllen = sizeof(u.buf);
cmsg = CMSG_FIRSTHDR(&amp;msg);
cmsg-&gt;cmsg_level = SOL_SOCKET;
cmsg-&gt;cmsg_type = SCM_RIGHTS;
cmsg-&gt;cmsg_len = CMSG_LEN(sizeof(myfds));
memcpy(CMSG_DATA(cmsg), myfds, sizeof(myfds));
</pre><p>For a complete code example that shows passing of file descriptors over a UNIX domain socket, see <b>seccomp_unotify</b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2)</p>
<p>RFC 2292</p>
