---
title: "UFFDIO_WAKE(2)"
name: "uffdio_wake"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_wake/"
description: "uffdio_wake – wake up a thread waiting for page-fault resolution"
---

<p>UFFDIO_WAKE – wake up a thread waiting for page-fault resolution</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_WAKE, const struct uffdio_range *argp);</code></pre><h2>DESCRIPTION</h2>
<p>Wake up the thread waiting for page-fault resolution on a specified memory address range.</p>
<p>The <b>UFFDIO_WAKE</b> operation is used in conjunction with <b>UFFDIO_COPY</b> and <b>UFFDIO_ZEROPAGE</b> operations that have the <b>UFFDIO_COPY_MODE_DONTWAKE</b> or <b>UFFDIO_ZEROPAGE_MODE_DONTWAKE</b> bit set in the <i>mode</i> field. The userfault monitor can perform several <b>UFFDIO_COPY</b> and <b>UFFDIO_ZEROPAGE</b> operations in a batch and then explicitly wake up the faulting thread using <b>UFFDIO_WAKE</b>.</p> <h2>RETURN VALUE</h2>
<p>This <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation returns 0 on success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>start</i> or the <i>len</i> field of the <i>ufdio_range</i> structure was not a multiple of the system page size; or <i>len</i> was zero; or the specified range was otherwise invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-uffdio_register/">UFFDIO_REGISTER</a></b>(2const), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
