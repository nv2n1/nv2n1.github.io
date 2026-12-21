---
title: "UFFDIO_CONTINUE(2)"
name: "uffdio_continue"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_continue/"
description: "UFFDIO_CONTINUE – resolve a minor page fault"
---

<p>UFFDIO_CONTINUE – resolve a minor page fault</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_CONTINUE, struct uffdio_continue *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_continue {
    struct uffdio_range  range;
                     /* Range to install PTEs for and continue */
    __u64   mode;    /* Flags controlling the behavior of continue */
    __s64   mapped;  /* Number of bytes mapped, or negated error */
};</code></pre><h2>DESCRIPTION</h2>
<p>Resolve a minor page fault by installing page table entries for existing pages in the page cache.</p>
<p>The following value may be bitwise ORed in <i>mode</i> to change the behavior of the <b>UFFDIO_CONTINUE</b> operation:</p>
<dl> 
<dt><b>UFFDIO_CONTINUE_MODE_DONTWAKE</b></dt> 
<dd>Do not wake up the thread that waits for page-fault resolution.</dd>
</dl>
<p>The <i>mapped</i> field is used by the kernel to return the number of bytes that were actually mapped, or an error in the same manner as <b>UFFDIO_COPY</b>. If the value returned in the <i>mapped</i> field doesn't match the value that was specified in <i>range.len</i>, the operation fails with the error <b>EAGAIN</b>. The <i>mapped</i> field is output-only; it is not read by the <b>UFFDIO_CONTINUE</b> operation.</p> <h2>RETURN VALUE</h2>
<p>This <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation returns 0 on success. In this case, the entire area was mapped. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The number of bytes mapped (i.e., the value returned in the <i>mapped</i> field) does not equal the value that was specified in the <i>range.len</i> field.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>One or more pages were already mapped in the given range.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>No existing page could be found in the page cache for the given range.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>range.start</i> or <i>range.len</i> was not a multiple of the system page size; or <i>range.len</i> was zero; or the range specified was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid bit was specified in the <i>mode</i> field.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The faulting process has changed its virtual memory layout simultaneously with an outstanding <b>UFFDIO_CONTINUE</b> operation.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocating memory needed to setup the page table mappings failed.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The faulting process has exited at the time of a <b>UFFDIO_CONTINUE</b> operation.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.13.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
