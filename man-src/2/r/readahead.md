---

title: "readahead(2)"
name: "readahead"
section: "2"
letter: "r"
url: "/docs/linux/man/2-readahead/"
description: "readahead – initiate file readahead into page cache"
---

<p>readahead – initiate file readahead into page cache</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#define _FILE_OFFSET_BITS 64
#include &lt;fcntl.h&gt;
ssize_t readahead(int fd, off_t offset, size_t count);</code></pre><h2>DESCRIPTION</h2>
<p><b>readahead</b>() initiates readahead on a file so that subsequent reads from that file will be satisfied from the cache, and not block on disk I/O (assuming the readahead was initiated early enough and that other activity on the system did not in the meantime flush pages from the cache).</p>
<p>The <i>fd</i> argument is a file descriptor identifying the file which is to be read. The <i>offset</i> argument specifies the starting point from which data is to be read and <i>count</i> specifies the number of bytes to be read. I/O is performed in whole pages, so that <i>offset</i> is effectively rounded down to a page boundary and bytes are read up to the next page boundary greater than or equal to <i>(offset+count)</i>. <b>readahead</b>() does not read beyond the end of the file. The file offset of the open file description referred to by the file descriptor <i>fd</i> is left unchanged.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>readahead</b>() returns 0; on failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor or is not open for reading.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> does not refer to a file type to which <b>readahead</b>() can be applied.</dd>
</dl> <h2>VERSIONS</h2>
<p>On some 32-bit architectures, the calling signature for this system call differs, for the reasons described in <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.13, glibc 2.3.</p> <h2>NOTES</h2>
<p><b>_FILE_OFFSET_BITS</b> should be defined to be 64 in code that uses a pointer to <b>readahead</b>, if the code is intended to be portable to traditional 32-bit x86 and ARM platforms where <b>off_t</b>'s width defaults to 32 bits.</p> <h2>BUGS</h2>
<p><b>readahead</b>() attempts to schedule the reads in the background and return immediately. However, it may block while it reads the filesystem metadata needed to locate the requested blocks. This occurs frequently with ext[234] on large files using indirect blocks instead of extents, giving the appearance that the call blocks until the requested data has been read.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2)</p>
