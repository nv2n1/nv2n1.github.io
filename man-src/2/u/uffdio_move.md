---
title: "UFFDIO_MOVE(2)"
name: "uffdio_move"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_move/"
description: "uffdio_move – atomically move a continuous memory chunk into the userfault registered range"
---

<p>UFFDIO_MOVE – atomically move a continuous memory chunk into the userfault registered range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_MOVE, struct uffdio_move *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_move {
    __u64  dst;   /* Destination of move */
    __u64  src;   /* Source of move */
    __u64  len;   /* Number of bytes to move */
    __u64  mode;  /* Flags controlling behavior of move */
    __s64  move;  /* Number of bytes moved, or negated error */
};</code></pre><h2>DESCRIPTION</h2>
<p>Atomically move a continuous memory chunk into the userfault registered range and optionally wake up the blocked thread.</p>
<p>The following value may be bitwise ORed in <i>.mode</i> to change the behavior of the <b>UFFDIO_MOVE</b> operation:</p>
<dl> 
<dt><b>UFFDIO_MOVE_MODE_DONTWAKE</b></dt> 
<dd>Do not wake up the thread that waits for page-fault resolution</dd> 
<dt><b>UFFDIO_MOVE_MODE_ALLOW_SRC_HOLES</b></dt> 
<dd>Allow holes in the source virtual range that is being moved. When not specified, the holes will result in <b>ENOENT</b> error. When specified, the holes will be accounted as successfully moved memory. This is mostly useful to move hugepage aligned virtual regions without knowing if there are transparent hugepages in the regions or not, but preventing the risk of having to split the hugepage during the operation.</dd>
</dl>
<p>The <i>.move</i> field is used by the kernel to return the number of bytes that was actually moved, or an error (a negated <i>errno</i>-style value). The <i>.move</i> field is output-only; it is not read by the <b>UFFDIO_MOVE</b> operation.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. In this case, the entire area was moved.</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The number of bytes moved (i.e., the value returned in the <i>.move</i> field) does not equal the value that was specified in the <i>.len</i> field.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>.dst</i> or <i>.len</i> was not a multiple of the system page size, or the range specified by <i>.src</i> and <i>.len</i> or <i>.dst</i> and <i>.len</i> was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid bit was specified in the <i>.mode</i> field.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The source virtual memory range has unmapped holes and <b>UFFDIO_MOVE_MODE_ALLOW_SRC_HOLES</b> is not set.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The destination virtual memory range is fully or partially mapped.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The pages in the source virtual memory range are either pinned or not exclusive to the process. Once KSM deduplicates pages or <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) COW-shares pages during <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) with child processes, they are no longer exclusive. The kernel might only perform lightweight checks for detecting whether the pages are exclusive. To make the operation more likely to succeed, KSM should be disabled, <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) should be avoided or <b>MADV_DONTFORK</b> should be configured for the source virtual memory area before <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocating memory needed for the operation failed.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The target process has exited at the time of a <b>UFFDIO_MOVE</b> operation.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
