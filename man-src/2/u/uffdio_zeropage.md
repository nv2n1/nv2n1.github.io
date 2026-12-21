---
title: "UFFDIO_ZEROPAGE(2)"
name: "uffdio_zeropage"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_zeropage/"
description: "UFFDIO_ZEROPAGE – zero out a memory range registered with userfaultfd"
---

<p>UFFDIO_ZEROPAGE – zero out a memory range registered with userfaultfd</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_ZEROPAGE, struct uffdio_zeropage *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_zeropage {
    struct uffdio_range  range;
    __u64                mode;      /* Flags controlling behavior */
    __s64                zeropage;  /* Number of bytes zeroed */
};</code></pre><h2>DESCRIPTION</h2>
<p>Zero out a memory range registered with userfaultfd.</p>
<p>The following value may be bitwise ORed in <i>mode</i> to change the behavior of the <b>UFFDIO_ZEROPAGE</b> operation:</p>
<dl> 
<dt><b>UFFDIO_ZEROPAGE_MODE_DONTWAKE</b></dt> 
<dd>Do not wake up the thread that waits for page-fault resolution.</dd>
</dl>
<p>The <i>zeropage</i> field is used by the kernel to return the number of bytes that was actually zeroed, or an error in the same manner as <b>UFFDIO_COPY</b>. If the value returned in the <i>zeropage</i> field doesn't match the value that was specified in <i>range.len</i>, the operation fails with the error <b>EAGAIN</b>. The <i>zeropage</i> field is output-only; it is not read by the <b>UFFDIO_ZEROPAGE</b> operation.</p> <h2>RETURN VALUE</h2>
<p>This <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation returns 0 on success. In this case, the entire area was zeroed. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The number of bytes zeroed (i.e., the value returned in the <i>zeropage</i> field) does not equal the value that was specified in the <i>range.len</i> field.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>range.start</i> or <i>range.len</i> was not a multiple of the system page size; or <i>range.len</i> was zero; or the range specified was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid bit was specified in the <i>mode</i> field.</dd> 
<dt><b>ESRCH</b> (since Linux 4.13)</dt> 
<dd>The faulting process has exited at the time of a <b>UFFDIO_ZEROPAGE</b> operation.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
