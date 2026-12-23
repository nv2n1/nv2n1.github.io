---
title: "iovec(3)"
name: "iovec"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iovec/"
description: "iovec – Vector I/O data structure"
---

<p>iovec – Vector I/O data structure</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/uio.h&gt;
struct iovec {
    void   *iov_base;  /* Starting address */
    size_t  iov_len;   /* Size of the memory pointed to by 
iov_base. */
};</code></pre><h2>DESCRIPTION</h2>
<p>Describes a region of memory, beginning at <i>iov_base</i> address and with the size of <i>iov_len</i> bytes. System calls use arrays of this structure, where each element of the array represents a memory region, and the whole array represents a vector of memory regions. The maximum number of <i>iovec</i> structures in that array is limited by <b>IOV_MAX</b> (defined in <i>&lt;limits.h&gt;</i>, or accessible via the call <i>sysconf(_SC_IOV_MAX)</i>).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SUSv1, POSIX.1-2001 XSI.</p> <h2>NOTES</h2>
<p>The following header also provides this type: <i>&lt;sys/socket.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>process_madvise</b>(2), <b><a href="/docs/linux/man/2-readv/">readv</a></b>(2)</p>
