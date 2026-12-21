---

title: "close(2)"
name: "close"
section: "2"
letter: "c"
url: "/docs/linux/man/2-close/"
description: "close – close a file descriptor"
---

<p>close – close a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int close(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>close</b>() closes a file descriptor, so that it no longer refers to any file and may be reused. Any record locks (see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) held on the file it was associated with, and owned by the process, are removed regardless of the file descriptor that was used to obtain the lock. This has some unfortunate consequences and one should be extra careful when using advisory record locking. See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) for discussion of the risks and consequences as well as for the (probably preferred) open file description locks.</p>
<p>If <i>fd</i> is the last file descriptor referring to the underlying open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)), the resources associated with the open file description are freed; if the file descriptor was the last reference to a file which has been removed using <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), the file is deleted.</p> <h2>RETURN VALUE</h2>
<p><b>close</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> isn't a valid open file descriptor.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <b>close</b>() call was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred.</dd> 
<dt><b>ENOSPC</b></dt> 
 
<dt><b>EDQUOT</b></dt> 
<dd>On NFS, these errors are not normally reported against the first write which exceeds the available storage space, but instead against a subsequent <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), or <b>close</b>().</dd>
</dl>
<p>See CAVEATS for a discussion of why <b>close</b>() should not be retried after an error.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p> <h2>NOTES</h2>
<p>The close-on-exec file descriptor flag can be used to ensure that a file descriptor is automatically closed upon a successful <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2); see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) for details.</p> <h2>CAVEATS</h2>
<p>A successful close does not guarantee that the data has been successfully saved to disk, as the kernel uses the buffer cache to defer writes. Typically, filesystems do not flush buffers when a file is closed. If you need to be sure that the data is physically stored on the underlying disk, use <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2). (It will depend on the disk hardware at this point.)</p> <h3>Multithreaded processes and close()</h3>
<p>It is probably unwise to close file descriptors while they may be in use by system calls in other threads in the same process. Since a file descriptor may be reused, there are some obscure race conditions that may cause unintended side effects.</p>
<p>Furthermore, consider the following scenario where two threads are performing operations on the same file descriptor:</p>
<dl> 
<dt>(1)</dt> 
<dd>One thread is blocked in an I/O system call on the file descriptor. For example, it is trying to <b><a href="/docs/linux/man/2-write/">write</a></b>(2) to a pipe that is already full, or trying to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from a stream socket which currently has no available data.</dd> 
<dt>(2)</dt> 
<dd>Another thread closes the file descriptor.</dd>
</dl>
<p>The behavior in this situation varies across systems. On some systems, when the file descriptor is closed, the blocking system call returns immediately with an error.</p>
<p>On Linux (and possibly some other systems), the behavior is different: the blocking I/O system call holds a reference to the underlying open file description, and this reference keeps the description open until the I/O system call completes. (See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for a discussion of open file descriptions.) Thus, the blocking system call in the first thread may successfully complete after the <b>close</b>() in the second thread.</p> <h3>Dealing with error returns from close()</h3>
<p>A careful programmer will check the return value of <b>close</b>(), since it is quite possible that errors on a previous <b><a href="/docs/linux/man/2-write/">write</a></b>(2) operation are reported only on the final <b>close</b>() that releases the open file description. Failing to check the return value when closing a file may lead to <i>silent</i> loss of data. This can especially be observed with NFS and with disk quota.</p>
<p>Note, however, that a failure return should be used only for diagnostic purposes (i.e., a warning to the application that there may still be I/O pending or there may have been failed I/O) or remedial purposes (e.g., writing the file once more or creating a backup).</p>
<p>Retrying the <b>close</b>() after a failure return is the wrong thing to do, since this may cause a reused file descriptor from another thread to be closed. This can occur because the Linux kernel <i>always</i> releases the file descriptor early in the close operation, freeing it for reuse; the steps that may return an error, such as flushing data to the filesystem or device, occur only later in the close operation.</p>
<p>Many other implementations similarly always close the file descriptor (except in the case of <b>EBADF</b>, meaning that the file descriptor was invalid) even if they subsequently report an error on return from <b>close</b>(). POSIX.1-2008 was silent on this point.</p>
<p>A careful programmer who wants to know about I/O errors may precede <b>close</b>() with a call to <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2).</p>
<p>The <b>EINTR</b> error is a somewhat special case. Regarding the <b>EINTR</b> error, POSIX.1-2008 said:</p>

<p>If <b>close</b>() is interrupted by a signal that is to be caught, it shall return -1 with <i>errno</i> set to <b>EINTR</b> and the state of <i>fd</i> is unspecified.</p>
<p>This permits the behavior that occurs on Linux and many other implementations, where, as with other errors that may be reported by <b>close</b>(), the file descriptor is guaranteed to be closed. However, it also permits another possibility: that the implementation returns an <b>EINTR</b> error and keeps the file descriptor open. (According to its documentation, HP-UX's <b>close</b>() does this.) The caller must then once more use <b>close</b>() to close the file descriptor, to avoid file descriptor leaks. This divergence in implementation behaviors provides a difficult hurdle for portable applications, since on many implementations, <b>close</b>() must not be called again after an <b>EINTR</b> error, and on at least one, <b>close</b>() must be called again.</p>
<p>POSIX.1-2024 standardized the behavior of HP-UX, making Linux and many other implementations non-conforming. There are no plans to change the behavior on Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close_range/">close_range</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3)</p>
