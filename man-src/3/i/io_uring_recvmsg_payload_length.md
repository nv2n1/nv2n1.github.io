---
title: "io_uring_recvmsg_payload_length(3)"
name: "io_uring_recvmsg_payload_length"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_recvmsg_payload_length/"
description: "io_uring_recvmsg_out – access data from multishot recvmsg"
---

<p>io_uring_recvmsg_out – access data from multishot recvmsg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
struct io_uring_recvmsg_out *io_uring_recvmsg_validate(void *buf,
                                                       int buf_len,
                                                       struct msghdr *msgh);
void *io_uring_recvmsg_name(struct io_uring_recvmsg_out *o);
struct cmsghdr *io_uring_recvmsg_cmsg_firsthdr(struct io_uring_recvmsg_out *o,
                                               struct msghdr *msgh);
struct cmsghdr *io_uring_recvmsg_cmsg_nexthdr(struct io_uring_recvmsg_out *o,
                                              struct msghdr *msgh,
                                              struct cmsghdr *cmsg);
void *io_uring_recvmsg_payload(struct io_uring_recvmsg_out *o,
                               struct msghdr *msgh);
unsigned int io_uring_recvmsg_payload_length(struct io_uring_recvmsg_out *o,
                                             int buf_len,
                                             struct msghdr *msgh);
</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to access data in the payload delivered by <b>io_uring_prep_recvmsg_multishot</b>(3).</p>
<p><i>msgh</i> should point to the <i>struct msghdr</i> submitted with the request.</p>
<p><b>io_uring_recvmsg_validate</b>(3) will validate a buffer delivered by <b>io_uring_prep_recvmsg_multishot</b>(3) and extract the <i>io_uring_recvmsg_out</i> if it is valid, returning a pointer to it or else NULL.</p>
<p>The structure is defined as follows:</p>

<pre>struct io_uring_recvmsg_out {
        __u32 namelen;    /* Name byte count as would have been populated
                           * by recvmsg(2) */
        __u32 controllen; /* Control byte count */
        __u32 payloadlen; /* Payload byte count as would have been returned
                           * by recvmsg(2) */
        __u32 flags;      /* Flags result as would have been populated
                           * by recvmsg(2) */
};
</pre>
<ul> <li> <pre><b>io_uring_recvmsg_name</b>(3)
returns a pointer to the name in the buffer.</pre> </li> <li> <pre><b>io_uring_recvmsg_cmsg_firsthdr</b>(3)
returns a pointer to the first cmsg in the buffer, or NULL.</pre> </li> <li> <pre><b>io_uring_recvmsg_cmsg_nexthdr</b>(3)
returns a pointer to the next cmsg in the buffer, or NULL.</pre> </li> <li> <pre><b>io_uring_recvmsg_payload</b>(3)
returns a pointer to the payload in the buffer.</pre> </li> <li> <pre><b>io_uring_recvmsg_payload_length</b>(3)
Calculates the usable payload length in bytes.
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring_prep_recvmsg_multishot</b>(3)</p>
