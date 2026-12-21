---

title: "alloc_hugepages(2)"
name: "alloc_hugepages"
section: "2"
letter: "a"
url: "/docs/linux/man/2-alloc_hugepages/"
description: "alloc_hugepages, free_hugepages – allocate or free huge pages"
---

<p>alloc_hugepages, free_hugepages – allocate or free huge pages</p> <h2>SYNOPSIS</h2>
<pre><code>void *syscall(size_t size;
              SYS_alloc_hugepages, int key,
              void addr[size], size_t size,
              int prot, int flag);
int syscall(SYS_free_hugepages, void *addr);</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The system calls <b>alloc_hugepages</b>() and <b>free_hugepages</b>() were introduced in Linux 2.5.36 and removed again in Linux 2.5.54. They existed only on i386 and ia64 (when built with <b>CONFIG_HUGETLB_PAGE</b>). In Linux 2.4.20, the syscall numbers exist, but the calls fail with the error <b>ENOSYS</b>.</p>
<p>On i386 the memory management hardware knows about ordinary pages (4 KiB) and huge pages (2 or 4 MiB). Similarly ia64 knows about huge pages of several sizes. These system calls serve to map huge pages into the process's memory or to free them again. Huge pages are locked into memory, and are not swapped.</p>
<p>The <i>key</i> argument is an identifier. When zero the pages are private, and not inherited by children. When positive the pages are shared with other applications using the same <i>key</i>, and inherited by child processes.</p>
<p>The <i>addr</i> argument of <b>free_hugepages</b>() tells which page is being freed: it was the return value of a call to <b>alloc_hugepages</b>(). (The memory is first actually freed when all users have released it.) The <i>addr</i> argument of <b>alloc_hugepages</b>() is a hint, that the kernel may or may not follow. Addresses must be properly aligned.</p>
<p>The <i>size</i> argument is the size of the required segment. It must be a multiple of the huge page size.</p>
<p>The <i>prot</i> argument specifies the memory protection of the segment. It is one of <b>PROT_READ</b>, <b>PROT_WRITE</b>, <b>PROT_EXEC</b>.</p>
<p>The <i>flag</i> argument is ignored, unless <i>key</i> is positive. In that case, if <i>flag</i> is <b>IPC_CREAT</b>, then a new huge page segment is created when none with the given key existed. If this flag is not set, then <b>ENOENT</b> is returned when no segment with the given key exists.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>alloc_hugepages</b>() returns the allocated virtual address, and <b>free_hugepages</b>() returns zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The system call is not supported on this kernel.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/sys/vm/nr_hugepages</i></dt> 
<dd>Number of configured hugetlb pages. This can be read and written.</dd> 
<dt><i>/proc/meminfo</i></dt> 
<dd>Gives info on the number of configured hugetlb pages and on their size in the three variables HugePages_Total, HugePages_Free, Hugepagesize.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on Intel processors.</p> <h2>HISTORY</h2>
<p>These system calls are gone; they existed only in Linux 2.5.36 through to Linux 2.5.54.</p> <h2>NOTES</h2>
<p>Now the hugetlbfs filesystem can be used instead. Memory backed by huge pages (if the CPU supports them) is obtained by using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to map files in this virtual filesystem.</p>
<p>The maximal number of huge pages can be specified using the <b>hugepages=</b> boot parameter.</p>
