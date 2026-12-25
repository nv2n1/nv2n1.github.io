---
title: "UFFDIO_UNREGISTER(2)"
name: "uffdio_unregister"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_unregister/"
description: "uffdio_unregister – unregister a memory address range from userfaultfd"
---

<p>UFFDIO_UNREGISTER – unregister a memory address range from userfaultfd</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_UNREGISTER, const struct uffdio_range *argp);</code></pre><h2>DESCRIPTION</h2>
<p>Unregister a memory address range from userfaultfd. The pages in the range must be “compatible” (see <b><a href="/docs/linux/man/2-uffdio_register/">UFFDIO_REGISTER</a></b>(2const)).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>argp-&gt;start</i> or the <i>argp-&gt;len</i> fields was not a multiple of the system page size; or the <i>argp-&gt;len</i> field was zero; or these fields were otherwise invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>There as an incompatible mapping in the specified address range.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>There was no mapping in the specified address range.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-uffdio_register/">UFFDIO_REGISTER</a></b>(2const), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
