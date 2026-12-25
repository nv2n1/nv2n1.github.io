---
title: "UFFDIO_RWPROTECT(2)"
name: "uffdio_rwprotect"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_rwprotect/"
description: "uffdio_rwprotect – read-write-protect or un-protect a userfaultfd-registered memory range"
---

<p>UFFDIO_RWPROTECT – read-write-protect or un-protect a userfaultfd-registered memory range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_RWPROTECT, struct uffdio_rwprotect *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_rwprotect {
    struct uffdio_range  range;  /* Range to change RWP on */
    __u64                mode;   /* Mode flags */
};</code></pre><h2>DESCRIPTION</h2>
<p>Read-write-protect or un-protect a userfaultfd-registered memory range registered with mode <b>UFFDIO_REGISTER_MODE_RWP</b>.</p>
<p>The following mode bits are supported:</p>
<dl> 
<dt><b>UFFDIO_RWPROTECT_MODE_RWP</b></dt> 
<dd>When this mode bit is set, the ioctl installs read-write protection on every page present in the range specified by <i>.range</i>. Otherwise the ioctl removes read-write protection from the range, which is also how a fault handler resolves an <b>UFFD_PAGEFAULT_FLAG_RWP</b> notification.</dd> 
<dt><b>UFFDIO_RWPROTECT_MODE_DONTWAKE</b></dt> 
<dd>When this mode bit is set, do not wake up any thread that waits for page-fault resolution after the operation. This can be specified only if <b>UFFDIO_RWPROTECT_MODE_RWP</b> is not specified.</dd>
</dl>
<p>Read-write protection only affects pages that are currently populated in the range; unmapped addresses are left untouched. For anonymous mappings, protection is preserved across page reclaim (the marker rides on the swap entry) and migration. For shmem and file-backed mappings, protection is dropped when the backing page is reclaimed. Callers must also re-arm a range with <b>UFFDIO_RWPROTECT</b> after any operation that explicitly drops the underlying page: <b>MADV_DONTNEED</b> on anonymous memory, hole-punch on shmem, truncation of a file mapping.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>start</i> or the <i>len</i> field of the <i>uffdio_range</i> structure was not a multiple of the system page size, or <i>len</i> was zero, or the specified range was otherwise invalid, or an invalid mode bit was specified, or <b>UFFDIO_RWPROTECT_MODE_DONTWAKE</b> was specified together with <b>UFFDIO_RWPROTECT_MODE_RWP</b>.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The process was interrupted; retry this call.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The range specified in <i>.range</i> is not valid; for example, the virtual address does not exist, or part of the range is not registered with <b>UFFDIO_REGISTER_MODE_RWP</b>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Encountered a generic fault during processing.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 7.2.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
