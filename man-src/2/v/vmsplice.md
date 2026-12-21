---

title: "vmsplice(2)"
name: "vmsplice"
section: "2"
letter: "v"
url: "/docs/linux/man/2-vmsplice/"
description: "vmsplice – splice user pages to/from a pipe"
---

<p>vmsplice – splice user pages to/from a pipe</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;
ssize_t vmsplice(int fd, const struct iovec *iov,
                 size_t nr_segs, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>fd</i> is opened for writing, the <b>vmsplice</b>() system call maps <i>nr_segs</i> ranges of user memory described by <i>iov</i> into a pipe. If <i>fd</i> is opened for reading, the <b>vmsplice</b>() system call fills <i>nr_segs</i> ranges of user memory described by <i>iov</i> from a pipe. The file descriptor <i>fd</i> must refer to a pipe.</p>
<p>The pointer <i>iov</i> points to an array of <i>iovec</i> structures as described in <b>iovec</b>(3type).</p>
<p>The <i>flags</i> argument is a bit mask that is composed by ORing together zero or more of the following values:</p>
<dl> 
<dt><b>SPLICE_F_MOVE</b></dt> 
<dd>Unused for <b>vmsplice</b>(); see <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2).</dd> 
<dt><b>SPLICE_F_NONBLOCK</b></dt> 
<dd>Do not block on I/O; see <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) for further details.</dd> 
<dt><b>SPLICE_F_MORE</b></dt> 
<dd>Currently has no effect for <b>vmsplice</b>(), but may be implemented in the future; see <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2).</dd> 
<dt><b>SPLICE_F_GIFT</b></dt> 
<dd>The user pages are a gift to the kernel. The application may not modify this memory ever, otherwise the page cache and on-disk data may differ. Gifting pages to the kernel means that a subsequent <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) <b>SPLICE_F_MOVE</b> can successfully move the pages; if this flag is not specified, then a subsequent <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) <b>SPLICE_F_MOVE</b> must copy the pages. Data must also be properly page aligned, both in memory and length.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>vmsplice</b>() returns the number of bytes transferred to the pipe. On error, <b>vmsplice</b>() returns -1 and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd><b>SPLICE_F_NONBLOCK</b> was specified in <i>flags</i>, and the operation would block.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> either not valid, or doesn't refer to a pipe.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>nr_segs</i> is greater than <b>IOV_MAX</b>; or memory not aligned if <b>SPLICE_F_GIFT</b> set.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.17, glibc 2.5.</p> <h2>NOTES</h2>
<p><b>vmsplice</b>() follows the other vectorized read/write type functions when it comes to limitations on the number of segments being passed in. This limit is <b>IOV_MAX</b> as defined in <i>&lt;limits.h&gt;</i>. Currently, this limit is 1024.</p>
<p><b>vmsplice</b>() really supports true splicing only from user memory to a pipe. In the opposite direction, it actually just copies the data to user space. But this makes the interface nice and symmetric and enables people to build on <b>vmsplice</b>() with room for future improvement in performance.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-splice/">splice</a></b>(2), <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2), <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)</p>
