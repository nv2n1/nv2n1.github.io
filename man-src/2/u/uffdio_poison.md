---
title: "UFFDIO_POISON(2)"
name: "uffdio_poison"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_poison/"
description: "UFFDIO_POISON – mark an address range as \"poisoned\""
---

<p>UFFDIO_POISON – mark an address range as &quot;poisoned&quot;</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_POISON, ...);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_poison {
	struct uffdio_range  range;
	                  /* Range to install poison PTE markers in */
	__u64   mode;     /* Flags controlling the behavior of poison */
	__s64   updated;  /* Number of bytes poisoned, or negated error */
};</code></pre><h2>DESCRIPTION</h2>
<p>Mark an address range as &quot;poisoned&quot;. Future accesses to these addresses will raise a <b>SIGBUS</b> signal. Unlike <b>MADV_HWPOISON</b> this works by installing page table entries, rather than &quot;really&quot; poisoning the underlying physical pages. This means it only affects this particular address space.</p>
<p>The following value may be bitwise ORed in <i>mode</i> to change the behavior of the <b>UFFDIO_POISON</b> operation:</p>
<dl> 
<dt><b>UFFDIO_POISON_MODE_DONTWAKE</b></dt> 
<dd>Do not wake up the thread that waits for page-fault resolution.</dd>
</dl>
<p>The <i>updated</i> field is used by the kernel to return the number of bytes that were actually poisoned, or an error in the same manner as <b>UFFDIO_COPY</b>. If the value returned in the <i>updated</i> field doesn't match the value that was specified in <i>range.len</i>, the operation fails with the error <b>EAGAIN</b>. The <i>updated</i> field is output-only; it is not read by the <b>UFFDIO_POISON</b> operation.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. In this case, the entire area was poisoned.</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The number of bytes mapped (i.e., the value returned in the <i>updated</i> field) does not equal the value that was specified in the <i>range.len</i> field.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>range.start</i> or <i>range.len</i> was not a multiple of the system page size; or <i>range.len</i> was zero; or the range specified was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid bit was specified in the <i>mode</i> field.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>One or more pages were already mapped in the given range.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The faulting process has changed its virtual memory layout simultaneously with an outstanding <b>UFFDIO_POISON</b> operation.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocating memory for page table entries failed.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The faulting process has exited at the time of a <b>UFFDIO_POISON</b> operation.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.6.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
