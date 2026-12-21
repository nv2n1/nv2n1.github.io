---

title: "mincore(2)"
name: "mincore"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mincore/"
description: "mincore – determine whether pages are resident in memory"
---

<p>mincore – determine whether pages are resident in memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int mincore(size_t length;
            void addr[length], size_t length, unsigned char *vec);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>mincore():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>mincore</b>() returns a vector that indicates whether pages of the calling process's virtual memory are resident in core (RAM), and so will not cause a disk access (page fault) if referenced. The kernel returns residency information about the pages starting at the address <i>addr</i>, and continuing for <i>length</i> bytes.</p>
<p>The <i>addr</i> argument must be a multiple of the system page size. The <i>length</i> argument need not be a multiple of the page size, but since residency information is returned for whole pages, <i>length</i> is effectively rounded up to the next multiple of the page size. One may obtain the page size (<b>PAGE_SIZE</b>) using <i>sysconf(_SC_PAGESIZE)</i>.</p>
<p>The <i>vec</i> argument must point to an array containing at least <i>(length+PAGE_SIZE-1) / PAGE_SIZE</i> bytes. On return, the least significant bit of each byte will be set if the corresponding page is currently resident in memory, and be clear otherwise. (The settings of the other bits in each byte are undefined; these bits are reserved for possible later use.) Of course the information returned in <i>vec</i> is only a snapshot: pages that are not locked in memory can come and go at any moment, and the contents of <i>vec</i> may already be stale by the time this call returns.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mincore</b>() returns zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>EAGAIN</b> kernel is temporarily out of resources.</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>vec</i> points to an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is not a multiple of the page size.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd><i>length</i> is greater than (<i>TASK_SIZE</i> - <i>addr</i>). (This could occur if a negative value is specified for <i>length</i>, since that value will be interpreted as a large unsigned integer.) In Linux 2.6.11 and earlier, the error <b>EINVAL</b> was returned for this condition.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd><i>addr</i> to <i>addr</i> + <i>length</i> contained unmapped memory.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SunOS 4.1, 4.4BSD, FreeBSD 2.2, Solaris 8, Linux 2.3.99pre1, glibc 2.2, NetBSD 1.5, OpenBSD 2.9, AIX 5.1.</p> <h2>BUGS</h2>
<p>Before Linux 2.6.21, <b>mincore</b>() did not return correct information for <b>MAP_PRIVATE</b> mappings, or for nonlinear mappings (established using <b><a href="/docs/linux/man/2-remap_file_pages/">remap_file_pages</a></b>(2)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fincore/">fincore</a></b>(1), <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2), <b><a href="/docs/linux/man/3-posix_madvise/">posix_madvise</a></b>(3)</p>
