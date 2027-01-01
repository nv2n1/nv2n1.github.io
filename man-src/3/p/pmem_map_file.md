---
title: "pmem_map_file(3)"
name: "pmem_map_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem_map_file/"
description: "pmem_is_pmem(), pmem_map_file(), pmem_unmap() – check persistency, create and delete mappings"
---

<p><b>pmem_is_pmem</b>(), <b>pmem_map_file</b>(), <b>pmem_unmap</b>() - check persistency, create and delete mappings</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem.h&gt;
int pmem_is_pmem(const void *addr, size_t len);
void *pmem_map_file(const char *path, size_t len, int flags,
    mode_t mode, size_t *mapped_lenp, int *is_pmemp);
int pmem_unmap(void *addr, size_t len);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Most pmem-aware applications will take advantage of higher level libraries that alleviate the need for the application to call into <b>libpmem</b> directly. Application developers that wish to access raw memory mapped persistence directly (via <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)) and that wish to take on the responsibility for flushing stores to persistence will find the functions described in this section to be the most commonly used.</p>
<p>The <b>pmem_is_pmem</b>() function detects if the entire range [<i>addr</i>, <i>addr</i>+<i>len</i>) consists of persistent memory. Calling this function with a memory range that originates from a source different than <b>pmem_map_file()</b> is undefined. The implementation of <b>pmem_is_pmem</b>() requires a non-trivial amount of work to determine if the given range is entirely persistent memory. For this reason, it is better to call <b>pmem_is_pmem</b>() once when a range of memory is first encountered, save the result, and use the saved result to determine whether <b>pmem_persist</b>(3) or <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2) is appropriate for flushing changes to persistence. Calling <b>pmem_is_pmem</b>() each time changes are flushed to persistence will not perform well.</p>
<p>The <b>pmem_map_file</b>() function creates a new read/write mapping for a file. If <b>PMEM_FILE_CREATE</b> is not specified in <i>flags</i>, the entire existing file <i>path</i> is mapped, <i>len</i> must be zero, and <i>mode</i> is ignored. Otherwise, <i>path</i> is opened or created as specified by <i>flags</i> and <i>mode</i>, and <i>len</i> must be non-zero. <b>pmem_map_file</b>() maps the file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), but it also takes extra steps to make large page mappings more likely.</p>
<p>On success, <b>pmem_map_file</b>() returns a pointer to the mapped area. If <i>mapped_lenp</i> is not NULL, the length of the mapping is stored into *<i>mapped_lenp</i>. If <i>is_pmemp</i> is not NULL, a flag indicating whether the mapped file is actual pmem, or if <b>msync</b>() must be used to flush writes for the mapped range, is stored into *<i>is_pmemp</i>.</p>
<p>The <i>flags</i> argument is 0 or the bitwise OR of one or more of the following file creation flags:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_FILE_CREATE</b> - Create the file named <i>path</i> if it does not exist. <i>len</i> must be non-zero and specifies the size of the file to be created. If the file already exists, it will be extended or truncated to <i>len.</i> The new or existing file is then fully allocated to size <i>len</i> using <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3). <i>mode</i> specifies the mode to use in case a new file is created (see <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2)).</dd>
</dl>
<p>The remaining flags modify the behavior of <b>pmem_map_file</b>() when <b>PMEM_FILE_CREATE</b> is specified.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_FILE_EXCL</b> - If specified in conjunction with <b>PMEM_FILE_CREATE</b>, and <i>path</i> already exists, then <b>pmem_map_file</b>() will fail with <b>EEXIST</b>. Otherwise, has the same meaning as <b>O_EXCL</b> on <b><a href="/docs/linux/man/2-open/">open</a></b>(2), which is generally undefined.</dd> 
<dt>•</dt> 
<dd><b>PMEM_FILE_SPARSE</b> - When specified in conjunction with <b>PMEM_FILE_CREATE</b>, create a sparse (holey) file using <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) rather than allocating it using <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3). Otherwise ignored.</dd> 
<dt>•</dt> 
<dd><b>PMEM_FILE_TMPFILE</b> - Create a mapping for an unnamed temporary file. Must be specified with <b>PMEM_FILE_CREATE</b>. <i>len</i> must be non-zero, <i>mode</i> is ignored (the temporary file is always created with mode 0600), and <i>path</i> must specify an existing directory name. If the underlying file system supports <b>O_TMPFILE</b>, the unnamed temporary file is created in the filesystem containing the directory <i>path</i>; if <b>PMEM_FILE_EXCL</b> is also specified, the temporary file may not subsequently be linked into the filesystem (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)). Otherwise, the file is created in <i>path</i> and immediately unlinked.</dd>
</dl>
<p>The <i>path</i> can point to a Device DAX. In this case only the <b>PMEM_FILE_CREATE</b> and <b>PMEM_FILE_SPARSE</b> flags are valid, but they are both ignored. For Device DAX mappings, <i>len</i> must be equal to either 0 or the exact size of the device.</p>
<p>To delete mappings created with <b>pmem_map_file</b>(), use <b>pmem_unmap</b>().</p>
<p>The <b>pmem_unmap</b>() function deletes all the mappings for the specified address range, and causes further references to addresses within the range to generate invalid memory references. It will use the address specified by the parameter <i>addr</i>, where <i>addr</i> must be a previously mapped region. <b>pmem_unmap</b>() will delete the mappings using <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem_is_pmem</b>() function returns true only if the entire range [<i>addr</i>, <i>addr</i>+<i>len</i>) consists of persistent memory. A true return from <b>pmem_is_pmem</b>() means it is safe to use <b>pmem_persist</b>(3) and the related functions to make changes durable for that memory range. See also <b>CAVEATS</b>.</p>
<p>On success, <b>pmem_map_file</b>() returns a pointer to the memory-mapped region and sets *<i>mapped_lenp</i> and *<i>is_pmemp</i> if they are not NULL. On error, it returns NULL, sets <i>errno</i> appropriately, and does not modify *<i>mapped_lenp</i> or *<i>is_pmemp</i>.</p>
<p>On success, <b>pmem_unmap</b>() returns 0. On error, it returns -1 and sets <i>errno</i> appropriately.</p> <h2>NOTES</h2>
<p>On Linux, <b>pmem_is_pmem</b>() returns true if the entire range was mapped directly from Device DAX (/dev/daxX.Y) without an intervening file system, or <b>MAP_SYNC</b> flag of <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b> is supported by the file system on Filesystem DAX.</p> <h2>CAVEATS</h2>
<p>The result of <b>pmem_is_pmem</b>() query is only valid for the mappings created using <b>pmem_map_file</b>(). For other memory regions, in particular those created by a direct call to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b>pmem_is_pmem</b>() always returns false, even if the queried range is entirely persistent memory.</p>
<p>Not all file systems support <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3). <b>pmem_map_file</b>() will fail if <b>PMEM_FILE_CREATE</b> is specified without <b>PMEM_FILE_SPARSE</b> and the underlying file system does not support <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-creat/">creat</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b>pmem_persist</b>(3), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3), <b>libpmem</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
