---
title: "posix_fallocate(2)"
name: "posix_fallocate"
section: "2"
letter: "p"
url: "/docs/linux/man/2-posix_fallocate/"
description: "posix_fallocate – pre-allocate storage for a range in a file"
---

<p><code>posix_fallocate</code> – pre-allocate storage for a range in a file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int
posix_fallocate(int fd, off_t offset, off_t len);</code></pre><h2>DESCRIPTION</h2>
<p>Required storage for the range <var>offset</var> to <var>offset +</var> <var>len</var> in the file referenced by <var>fd</var> is guaranteed to be allocated upon successful return. That is, if <code>posix_fallocate</code>() returns successfully, subsequent writes to the specified file data will not fail due to lack of free space on the file system storage media. Any existing file data in the specified range is unmodified. If <var>offset +</var> <var>len</var> is beyond the current file size, then <code>posix_fallocate</code>() will adjust the file size to <var>offset +</var> <var>len</var>. Otherwise, the file size will not be changed.</p>
<p>Space allocated by <code>posix_fallocate</code>() will be freed by a successful call to <a href="/docs/linux/man/2-creat/">creat</a>(2) or <a href="/docs/linux/man/2-open/">open</a>(2) that truncates the size of the file. Space allocated via <code>posix_fallocate</code>() may be freed by a successful call to <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2) that reduces the file size to a size smaller than <var>offset +</var> <var>len</var>.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>posix_fallocate</code>() returns zero. It returns an error on failure, without setting <var>errno</var>.</p> <h2>ERRORS</h2>
<p>Possible failure conditions:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid file descriptor.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument references a file that was opened without write permission.</dd> 
<dt>[<code>EFBIG</code>]</dt> 
<dd>The value of <var>offset +</var> <var>len</var> is greater than the maximum file size.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A signal was caught during execution.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>len</var> argument was less than or equal to zero, the <var>offset</var> argument was less than zero, or the operation is not supported by the file system.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to a file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>ENODEV</code>]</dt> 
<dd>The <var>fd</var> argument does not refer to a regular file.</dd> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>There is insufficient free space remaining on the file system storage media.</dd> 
<dt>[<code>ENOTCAPABLE</code>]</dt> 
<dd>The file descriptor <var>fd</var> has insufficient rights.</dd> 
<dt>[<code>ESPIPE</code>]</dt> 
<dd>The <var>fd</var> argument is associated with a pipe or FIFO.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-creat/">creat</a>(2), <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-unlink/">unlink</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>posix_fallocate</code>() system call conforms to IEEE Std 1003.1-2004 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>posix_fallocate</code>() function appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p><code>posix_fallocate</code>() and this manual page were initially written by Matthew Fleming &lt;<a href="mailto:mdf@FreeBSD.org">mdf@FreeBSD.org</a>&gt;.</p>
