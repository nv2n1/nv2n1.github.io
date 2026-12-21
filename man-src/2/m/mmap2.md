---

title: "mmap2(2)"
name: "mmap2"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mmap2/"
description: "mmap2 – map files or devices into memory"
---

<p>mmap2 – map files or devices into memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;    /* Definition of MAP_* and PROT_* constants */
#include &lt;sys/syscall.h&gt; /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
void *syscall(SYS_mmap2, unsigned long addr, unsigned long length,
              unsigned long prot, unsigned long flags,
              unsigned long fd, unsigned long pgoffset);</code></pre><h2>DESCRIPTION</h2>
<p>This is probably not the system call that you are interested in; instead, see <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), which describes the glibc wrapper function that invokes this system call.</p>
<p>The <b>mmap2</b>() system call provides the same interface as <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), except that the final argument specifies the offset into the file in 4096-byte units (instead of bytes, as is done by <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)). This enables applications that use a 32-bit <i>off_t</i> to map large files (up to 2^44 bytes).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mmap2</b>() returns a pointer to the mapped area. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Problem with getting the data from user space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(Various platforms where the page size is not 4096 bytes.) <i>offset * 4096</i> is not a multiple of the system page size.</dd>
</dl>
<p><b>mmap2</b>() can also return any of the errors described in <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</p> <h2>VERSIONS</h2>
<p>On architectures where this system call is present, the glibc <b>mmap</b>() wrapper function invokes this system call rather than the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) system call.</p>
<p>This system call does not exist on x86-64.</p>
<p>On ia64, the unit for <i>offset</i> is actually the system page size, rather than 4096 bytes.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.3.31.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getpagesize/">getpagesize</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3)</p>
