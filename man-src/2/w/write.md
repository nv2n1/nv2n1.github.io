---

title: "write(2)"
name: "write"
section: "2"
letter: "w"
url: "/docs/linux/man/2-write/"
description: "write – write to a file descriptor"
---

<p>write – write to a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
ssize_t write(size_t count;
              int fd, const void buf[count], size_t count);</code></pre><h2>DESCRIPTION</h2>
<p><b>write</b>() writes up to <i>count</i> bytes from the buffer starting at <i>buf</i> to the file referred to by the file descriptor <i>fd</i>.</p>
<p>The number of bytes written may be less than <i>count</i> if, for example, there is insufficient space on the underlying physical medium, or the <b>RLIMIT_FSIZE</b> resource limit is encountered (see <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)), or the call was interrupted by a signal handler after having written less than <i>count</i> bytes. (See also <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7).)</p>
<p>For a seekable file (i.e., one to which <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) may be applied, for example, a regular file) writing takes place at the file offset, and the file offset is incremented by the number of bytes actually written. If the file was <b><a href="/docs/linux/man/2-open/">open</a></b>(2)ed with <b>O_APPEND</b>, the file offset is first set to the end of the file before writing. The adjustment of the file offset and the write operation are performed as an atomic step.</p>
<p>POSIX requires that a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) that can be proved to occur after a <b>write</b>() has returned will return the new data. Note that not all filesystems are POSIX conforming.</p>
<p>According to POSIX.1, if <i>count</i> is greater than <b>SSIZE_MAX</b>, the result is implementation-defined; see NOTES for the upper limit on Linux.</p> <h2>RETURN VALUE</h2>
<p>On success, the number of bytes written is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>Note that a successful <b>write</b>() may transfer fewer than <i>count</i> bytes. Such partial writes can occur for various reasons; for example, because there was insufficient space on the disk device to write all of the requested bytes, or because a blocked <b>write</b>() to a socket, pipe, or similar was interrupted by a signal handler after it had transferred some, but before it had transferred all of the requested bytes. In the event of a partial write, the caller can make another <b>write</b>() call to transfer the remaining bytes. The subsequent call will either transfer further bytes or may result in an error (e.g., if the disk is now full).</p>
<p>If <i>count</i> is zero and <i>fd</i> refers to a regular file, then <b>write</b>() may return a failure status if one of the errors below is detected. If no errors are detected, or error detection is not performed, 0 is returned without causing any other effect. If <i>count</i> is zero and <i>fd</i> refers to a file other than a regular file, the results are not specified.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The file descriptor <i>fd</i> refers to a file other than a socket and has been marked nonblocking (<b>O_NONBLOCK</b>), and the write would block. See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for further details on the <b>O_NONBLOCK</b> flag.</dd> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The file descriptor <i>fd</i> refers to a socket and has been marked nonblocking (<b>O_NONBLOCK</b>), and the write would block. POSIX.1-2001 allows either error to be returned for this case, and does not require these constants to have the same value, so a portable application should check for both possibilities.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor or is not open for writing.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd><i>fd</i> refers to a datagram socket for which a peer address has not been set using <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2).</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The user's quota of disk blocks on the filesystem containing the file referred to by <i>fd</i> has been exhausted.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>buf</i> is outside your accessible address space.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>An attempt was made to write a file that exceeds the implementation-defined maximum file size or the process's file size limit, or to write at a position past the maximum allowed offset.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal before any data was written; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is attached to an object which is unsuitable for writing; or the file was opened with the <b>O_DIRECT</b> flag, and either the address specified in <i>buf</i>, the value specified in <i>count</i>, or the file offset is not suitably aligned.</dd> 
<dt><b>EIO</b></dt> 
<dd>A low-level I/O error occurred while modifying the inode. This error may relate to the write-back of data written by an earlier <b>write</b>(), which may have been issued to a different file descriptor on the same file. Since Linux 4.13, errors from write-back come with a promise that they <i>may</i> be reported by subsequent. <b>write</b>() requests, and <i>will</i> be reported by a subsequent <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) (whether or not they were also reported by <b>write</b>()). An alternate cause of <b>EIO</b> on networked filesystems is when an advisory lock had been taken out on the file descriptor and this lock has been lost. See the <i>Lost locks</i> section of <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) for further details.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The device containing the file referred to by <i>fd</i> has no room for the data.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The operation was prevented by a file seal; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd> 
<dt><b>EPIPE</b></dt> 
<dd><i>fd</i> is connected to a pipe or socket whose reading end is closed. When this happens the writing process will also receive a <b>SIGPIPE</b> signal. (Thus, the write return value is seen only if the program catches, blocks or ignores this signal.)</dd>
</dl>
<p>Other errors may occur, depending on the object connected to <i>fd</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD, POSIX.1-2001.</p>
<p>Under SVr4 a write may be interrupted and return <b>EINTR</b> at any point, not just before any data is written.</p> <h2>NOTES</h2>
<p>A successful return from <b>write</b>() does not make any guarantee that data has been committed to disk. On some filesystems, including NFS, it does not even guarantee that space has successfully been reserved for the data. In this case, some errors might be delayed until a future <b>write</b>(), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), or even <b><a href="/docs/linux/man/2-close/">close</a></b>(2). The only way to be sure is to call <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) after you are done writing all your data.</p>
<p>If a <b>write</b>() is interrupted by a signal handler before any bytes are written, then the call fails with the error <b>EINTR</b>; if it is interrupted after at least one byte has been written, the call succeeds, and returns the number of bytes written.</p>
<p>On Linux, <b>write</b>() (and similar system calls) will transfer at most 0x7ffff000 (2,147,479,552) bytes, returning the number of bytes actually transferred. (This is true on both 32-bit and 64-bit systems.)</p>
<p>An error return value while performing <b>write</b>() using direct I/O does not mean the entire write has failed. Partial data may be written and the data at the file offset on which the <b>write</b>() was attempted should be considered inconsistent.</p> <h2>BUGS</h2>
<p>According to POSIX.1-2008/SUSv4 Section XSI 2.9.7 (&quot;Thread Interactions with Regular File Operations&quot;):</p>

<p>All of the following functions shall be atomic with respect to each other in the effects specified in POSIX.1-2008 when they operate on regular files or symbolic links: ...</p>
<p>Among the APIs subsequently listed are <b>write</b>() and <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2). And among the effects that should be atomic across threads (and processes) are updates of the file offset. However, before Linux 3.14, this was not the case: if two processes that share an open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) perform a <b>write</b>() (or <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2)) at the same time, then the I/O operations were not atomic with respect to updating the file offset, with the result that the blocks of data output by the two processes might (incorrectly) overlap. This problem was fixed in Linux 3.14.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2), <b><a href="/docs/linux/man/3-fwrite/">fwrite</a></b>(3)</p>
