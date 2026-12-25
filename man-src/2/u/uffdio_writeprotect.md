---
title: "UFFDIO_WRITEPROTECT(2)"
name: "uffdio_writeprotect"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_writeprotect/"
description: "uffdio_writeprotect – write-protect or write-unprotect a userfaultfd-registered memory range"
---

<p>UFFDIO_WRITEPROTECT – write-protect or write-unprotect a userfaultfd-registered memory range</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_WRITEPROTECT, ...);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_writeprotect {
    struct uffdio_range  range;  /* Range to change write permission*/
    __u64                mode;   /* Mode to change write permission */
};</code></pre><h2>DESCRIPTION</h2>
<p>Write-protect or write-unprotect a userfaultfd-registered memory range registered with mode <b>UFFDIO_REGISTER_MODE_WP</b>.</p>
<p>There are two mode bits that are supported in this structure:</p>
<dl> 
<dt><b>UFFDIO_WRITEPROTECT_MODE_WP</b></dt> 
<dd>When this mode bit is set, the ioctl will be a write-protect operation upon the memory range specified by <i>range</i>. Otherwise it will be a write-unprotect operation upon the specified range, which can be used to resolve a userfaultfd write-protect page fault.</dd> 
<dt><b>UFFDIO_WRITEPROTECT_MODE_DONTWAKE</b></dt> 
<dd>When this mode bit is set, do not wake up any thread that waits for page-fault resolution after the operation. This can be specified only if <b>UFFDIO_WRITEPROTECT_MODE_WP</b> is not specified.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>start</i> or the <i>len</i> field of the <i>ufdio_range</i> structure was not a multiple of the system page size; or <i>len</i> was zero; or the specified range was otherwise invalid.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The process was interrupted; retry this call.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The range specified in <i>range</i> is not valid. For example, the virtual address does not exist, or not registered with userfaultfd write-protect mode.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Encountered a generic fault during processing.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.7.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>Documentation/admin-guide/mm/userfaultfd.rst</i> in the Linux kernel source tree</p>
