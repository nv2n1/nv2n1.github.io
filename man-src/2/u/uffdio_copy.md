---
title: "UFFDIO_COPY(2)"
name: "uffdio_copy"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_copy/"
description: "uffdio_copy – atomically copy a continuous memory chunk into the userfault registered range"
---

<p>UFFDIO_COPY – atomically copy a continuous memory chunk into the userfault registered range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_COPY, struct uffdio_copy *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_copy {
    __u64  dst;   /* Destination of copy */
    __u64  src;   /* Source of copy */
    __u64  len;   /* Number of bytes to copy */
    __u64  mode;  /* Flags controlling behavior of copy */
    __s64  copy;  /* Number of bytes copied, or negated error */
};</code></pre><h2>DESCRIPTION</h2>
<p>Atomically copy a continuous memory chunk into the userfault registered range and optionally wake up the blocked thread.</p>
<p>The following value may be bitwise ORed in <i>mode</i> to change the behavior of the <b>UFFDIO_COPY</b> operation:</p>
<dl> 
<dt><b>UFFDIO_COPY_MODE_DONTWAKE</b></dt> 
<dd>Do not wake up the thread that waits for page-fault resolution</dd> 
<dt><b>UFFDIO_COPY_MODE_WP</b></dt> 
<dd>Copy the page with read-only permission. This allows the user to trap the next write to the page, which will block and generate another write-protect userfault message. This is used only when both <b>UFFDIO_REGISTER_MODE_MISSING</b> and <b>UFFDIO_REGISTER_MODE_WP</b> modes are enabled for the registered range.</dd>
</dl>
<p>The <i>copy</i> field is used by the kernel to return the number of bytes that was actually copied, or an error (a negated <i>errno</i>-style value). The <i>copy</i> field is output-only; it is not read by the <b>UFFDIO_COPY</b> operation.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. In this case, the entire area was copied.</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The number of bytes copied (i.e., the value returned in the <i>copy</i> field) does not equal the value that was specified in the <i>len</i> field.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>dst</i> or <i>len</i> was not a multiple of the system page size, or the range specified by <i>src</i> and <i>len</i> or <i>dst</i> and <i>len</i> was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid bit was specified in the <i>mode</i> field.</dd> 
<dt><b>ENOENT</b> (since Linux 4.11)</dt> 
<dd>The faulting process has changed its virtual memory layout simultaneously with an outstanding <b>UFFDIO_COPY</b> operation.</dd> 
<dt><b>ENOSPC</b> (from Linux 4.11 until Linux 4.13)</dt> 
<dd>The faulting process has exited at the time of a <b>UFFDIO_COPY</b> operation.</dd> 
<dt><b>ESRCH</b> (since Linux 4.13)</dt> 
<dd>The faulting process has exited at the time of a <b>UFFDIO_COPY</b> operation.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
