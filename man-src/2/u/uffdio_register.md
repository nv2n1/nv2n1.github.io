---
title: "UFFDIO_REGISTER(2)"
name: "uffdio_register"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_register/"
description: "uffdio_register – register a memory address range with the userfaultfd object"
---

<p>UFFDIO_REGISTER – register a memory address range with the userfaultfd object</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_REGISTER, struct uffdio_register *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_range {
    __u64  start;   /* Start of range */
    __u64  len;     /* Size of range (bytes) */
};
struct uffdio_register {
    struct uffdio_range  range;
    __u64                mode;    /* Desired mode of operation (input) */
    __u64                ioctls;  /* Available ioctl()s (output) */
};</code></pre><h2>DESCRIPTION</h2>
<p>Register a memory address range with the userfaultfd object. The pages in the range must be “compatible”. Please refer to the list of register modes below for the compatible memory backends for each mode.</p>
<p>The <i>argp-&gt;range</i> field defines a memory range starting at <i>argp-&gt;range.start</i> and continuing for <i>argp-&gt;range.len</i> bytes that should be handled by the userfaultfd.</p>
<p>The <i>argp-&gt;mode</i> field defines the mode of operation desired for this memory region. The following values may be bitwise ORed to set the userfaultfd mode for the specified range:</p>
<dl> 
<dt><b>UFFDIO_REGISTER_MODE_MISSING</b></dt> 
<dd>Track page faults on missing pages. Since Linux 4.3, only private anonymous ranges are compatible. Since Linux 4.11, hugetlbfs and shared memory ranges are also compatible.</dd> 
<dt><b>UFFDIO_REGISTER_MODE_WP</b></dt> 
<dd>Track page faults on write-protected pages. Since Linux 5.7, only private anonymous ranges are compatible.</dd> 
<dt><b>UFFDIO_REGISTER_MODE_MINOR</b></dt> 
<dd>Track minor page faults. Since Linux 5.13, only hugetlbfs ranges are compatible. Since Linux 5.14, compatibility with shmem ranges was added.</dd> 
<dt><b>UFFDIO_REGISTER_MODE_RWP</b> (since Linux 7.2)</dt> 
<dd>Track page faults on read-write-protected pages. Every access (read or write) to a page present within the registered range generates a notification once the range has been protected with <b><a href="/docs/linux/man/2-uffdio_rwprotect/">UFFDIO_RWPROTECT</a></b>(2const). This mode cannot be combined with <b>UFFDIO_REGISTER_MODE_WP</b>; attempting to do so fails with <b>EINVAL</b>. Anonymous, shmem, and hugetlbfs ranges are compatible.</dd>
</dl>
<p>If the operation is successful, the kernel modifies the <i>argp-&gt;ioctls</i> bit-mask field to indicate which <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are available for the specified range. This returned bit mask can contain the following bits:</p>
<dl> 
<dt><b>1 &lt;&lt; _UFFDIO_COPY</b></dt> 
<dd>The <b>UFFDIO_COPY</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_WAKE</b></dt> 
<dd>The <b>UFFDIO_WAKE</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_WRITEPROTECT</b></dt> 
<dd>The <b>UFFDIO_WRITEPROTECT</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_ZEROPAGE</b></dt> 
<dd>The <b>UFFDIO_ZEROPAGE</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_CONTINUE</b></dt> 
<dd>The <b>UFFDIO_CONTINUE</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_POISON</b></dt> 
<dd>The <b>UFFDIO_POISON</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_RWPROTECT</b> (since Linux 7.2)</dt> 
<dd>The <b>UFFDIO_RWPROTECT</b> operation is supported. This bit is reported only when the range was registered with <b>UFFDIO_REGISTER_MODE_RWP</b> (which itself requires <b>UFFD_FEATURE_RWP</b> to have been negotiated).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>A mapping in the specified range is registered with another userfaultfd object.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>argp</i> refers to an address that is outside the calling process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid or unsupported bit was specified in the <i>mode</i> field; or the <i>mode</i> field was zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>There is no mapping in the specified address range.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>range.start</i> or <i>range.len</i> is not a multiple of the system page size; or, <i>range.len</i> is zero; or these fields are otherwise invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>There as an incompatible mapping in the specified address range.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-uffdio_unregister/">UFFDIO_UNREGISTER</a></b>(2const), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
