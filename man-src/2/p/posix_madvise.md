---
title: "posix_madvise(2)"
name: "posix_madvise"
section: "2"
letter: "p"
url: "/docs/linux/man/2-posix_madvise/"
description: "madvise, posix_madvise – give advice about use of memory"
---

<p><code>madvise</code>, <code>posix_madvise</code> – give advice about use of memory</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int
madvise(void *addr, size_t len, int behav);
int
posix_madvise(void *addr, size_t len, int behav);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>madvise</code>() system call allows a process that has knowledge of its memory behavior to describe it to the system. The <code>posix_madvise</code>() interface is identical, except it returns an error number on error and does not modify <var>errno</var>, and is provided for standards conformance.</p>
<p>The known behaviors are:</p>
<dl> 
<dt><code>MADV_NORMAL</code></dt> 
<dd>Tells the system to revert to the default paging behavior.</dd> 
<dt><code>MADV_RANDOM</code></dt> 
<dd>Is a hint that pages will be accessed randomly, and prefetching is likely not advantageous.</dd> 
<dt><code>MADV_SEQUENTIAL</code></dt> 
<dd>Causes the VM system to depress the priority of pages immediately preceding a given page when it is faulted in.</dd> 
<dt><code>MADV_WILLNEED</code></dt> 
<dd>Causes pages that are in a given virtual address range to temporarily have higher priority, and if they are in memory, decrease the likelihood of them being freed. Additionally, the pages that are already in memory will be immediately mapped into the process, thereby eliminating unnecessary overhead of going through the entire process of faulting the pages in. This WILL NOT fault pages in from backing store, but quickly map the pages already in memory into the calling process.</dd> 
<dt><code>MADV_DONTNEED</code></dt> 
<dd>Allows the VM system to decrease the in-memory priority of pages in the specified address range. Consequently, future references to this address range are more likely to incur a page fault.</dd> 
<dt><code>MADV_FREE</code></dt> 
<dd>Gives the VM system the freedom to free pages, and tells the system that information in the specified page range is no longer important. This is an efficient way of allowing <a href="/docs/linux/man/3-malloc/">malloc</a>(3) to free pages anywhere in the address space, while keeping the address space valid. The next time that the page is referenced, the page might be demand zeroed, or might contain the data that was there before the <code>MADV_FREE</code> call. References made to that address space range will not make the VM system page the information back in from backing store until the page is modified again.</dd> 
<dt><code>MADV_NOSYNC</code></dt> 
<dd>Request that the system not flush the data associated with this map to physical backing store unless it needs to. Typically this prevents the file system update daemon from gratuitously writing pages dirtied by the VM system to physical disk. Note that VM/file system coherency is always maintained, this feature simply ensures that the mapped data is only flush when it needs to be, usually by the system pager. <p>This feature is typically used when you want to use a file-backed shared memory area to communicate between processes (IPC) and do not particularly need the data being stored in that area to be physically written to disk. With this feature you get the equivalent performance with mmap that you would expect to get with SysV shared memory calls, but in a more controllable and less restrictive manner. However, note that this feature is not portable across UNIX platforms (though some may do the right thing by default). For more information see the MAP_NOSYNC section of <a href="/docs/linux/man/2-mmap/">mmap</a>(2)</p> </dd> 
<dt><code>MADV_AUTOSYNC</code></dt> 
<dd>Undoes the effects of MADV_NOSYNC for any future pages dirtied within the address range. The effect on pages already dirtied is indeterminate - they may or may not be reverted. You can guarantee reversion by using the <a href="/docs/linux/man/2-msync/">msync</a>(2) or <a href="/docs/linux/man/2-fsync/">fsync</a>(2) system calls.</dd> 
<dt><code>MADV_NOCORE</code></dt> 
<dd>Region is not included in a core file.</dd> 
<dt><code>MADV_CORE</code></dt> 
<dd>Include region in a core file.</dd> 
<dt><code>MADV_PROTECT</code></dt> 
<dd>Informs the VM system this process should not be killed when the swap space is exhausted. The process must have superuser privileges. This should be used judiciously in processes that must remain running for the system to properly function.</dd>
</dl>
<p>Portable programs that call the <code>posix_madvise</code>() interface should use the aliases <code>POSIX_MADV_NORMAL</code>, <code>POSIX_MADV_SEQUENTIAL</code>, <code>POSIX_MADV_RANDOM</code>, <code>POSIX_MADV_WILLNEED</code>, and <code>POSIX_MADV_DONTNEED</code> rather than the flags described above.</p> <h2>RETURN VALUES</h2>
<p>The <code>madvise</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>madvise</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>behav</var> argument is not valid.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The virtual address range specified by the <var>addr</var> and <var>len</var> arguments is not valid.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd><code>MADV_PROTECT</code> was specified and the process does not have superuser privileges.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mincore/">mincore</a>(2), <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2), <a href="/docs/linux/man/2-msync/">msync</a>(2), <a href="/docs/linux/man/2-munmap/">munmap</a>(2), <a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>posix_madvise</code>() interface conforms to IEEE Std 1003.1-2001 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>madvise</code>() system call first appeared in 4.4BSD.</p>
