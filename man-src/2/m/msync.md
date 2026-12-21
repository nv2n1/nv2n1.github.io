---

title: "msync(2)"
name: "msync"
section: "2"
letter: "m"
url: "/docs/linux/man/2-msync/"
description: "msync – synchronize a file with a memory map"
---

<p>msync – synchronize a file with a memory map</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int msync(size_t length;
          void addr[length], size_t length, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>msync</b>() flushes changes made to the in-core copy of a file that was mapped into memory using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) back to the filesystem. Without use of this call, there is no guarantee that changes are written back before <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) is called. To be more precise, the part of the file that corresponds to the memory area starting at <i>addr</i> and having length <i>length</i> is updated.</p>
<p>The <i>flags</i> argument should specify exactly one of <b>MS_ASYNC</b> and <b>MS_SYNC</b>, and may additionally include the <b>MS_INVALIDATE</b> bit. These bits have the following meanings:</p>
<dl> 
<dt><b>MS_ASYNC</b></dt> 
<dd>Specifies that an update be scheduled, but the call returns immediately.</dd> 
<dt><b>MS_SYNC</b></dt> 
<dd>Requests an update and waits for it to complete.</dd> 
<dt><b>MS_INVALIDATE</b></dt> 
<dd>Asks to invalidate other mappings of the same file (so that they can be updated with the fresh values just written).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd><b>MS_INVALIDATE</b> was specified in <i>flags</i>, and a memory lock exists for the specified address range.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is not a multiple of PAGESIZE; or any bit other than <b>MS_ASYNC</b> | <b>MS_INVALIDATE</b> | <b>MS_SYNC</b> is set in <i>flags</i>; or both <b>MS_SYNC</b> and <b>MS_ASYNC</b> are set in <i>flags</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The indicated memory (or part of it) was not mapped.</dd>
</dl> <h2>VERSIONS</h2>
<p>According to POSIX, either <b>MS_SYNC</b> or <b>MS_ASYNC</b> must be specified in <i>flags</i>, and indeed failure to include one of these flags will cause <b>msync</b>() to fail on some systems. However, Linux permits a call to <b>msync</b>() that specifies neither of these flags, with semantics that are (currently) equivalent to specifying <b>MS_ASYNC</b>. (Since Linux 2.6.19, <b>MS_ASYNC</b> is in fact a no-op, since the kernel properly tracks dirty pages and flushes them to storage as necessary.) Notwithstanding the Linux behavior, portable, future-proof applications should ensure that they specify either <b>MS_SYNC</b> or <b>MS_ASYNC</b> in <i>flags</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SUSv1, POSIX.1-1996.</p>
<p>This call was introduced in Linux 1.3.21, and then used <b>EFAULT</b> instead of <b>ENOMEM</b>. In Linux 2.4.19, this was changed to the POSIX value <b>ENOMEM</b>.</p>
<p>On POSIX systems on which <b>msync</b>() is available, both <b>_POSIX_MAPPED_FILES</b> and <b>_POSIX_SYNCHRONIZED_IO</b> are defined in <i>&lt;unistd.h&gt;</i> to a value greater than 0. (See also <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)</p>
<p>B.O. Gallmeister, POSIX.4, O'Reilly, pp. 128–129 and 389–391.</p>
