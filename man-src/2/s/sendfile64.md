---

title: "sendfile64(2)"
name: "sendfile64"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sendfile64/"
description: "sendfile – transfer data between file descriptors"
---

<p>sendfile – transfer data between file descriptors</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sendfile.h&gt;
ssize_t sendfile(int out_fd, int in_fd, off_t *_Nullable offset,
                 size_t count);</code></pre><h2>DESCRIPTION</h2>
<p><b>sendfile</b>() copies data between one file descriptor and another. Because this copying is done within the kernel, <b>sendfile</b>() is more efficient than the combination of <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2), which would require transferring data to and from user space.</p>
<p><i>in_fd</i> should be a file descriptor opened for reading and <i>out_fd</i> should be a descriptor opened for writing.</p>
<p>If <i>offset</i> is not NULL, then it points to a variable holding the file offset from which <b>sendfile</b>() will start reading data from <i>in_fd</i>. When <b>sendfile</b>() returns, this variable will be set to the offset of the byte following the last byte that was read. If <i>offset</i> is not NULL, then <b>sendfile</b>() does not modify the file offset of <i>in_fd</i>; otherwise the file offset is adjusted to reflect the number of bytes read from <i>in_fd</i>.</p>
<p>If <i>offset</i> is NULL, then data will be read from <i>in_fd</i> starting at the file offset, and the file offset will be updated by the call.</p>
<p><i>count</i> is the number of bytes to copy between the file descriptors.</p>
<p>The <i>in_fd</i> argument must correspond to a file which supports <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)-like operations (i.e., it cannot be a socket). Except since Linux 5.12 and if <i>out_fd</i> is a pipe, in which case <b>sendfile</b>() desugars to a <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) and its restrictions apply.</p>
<p>Before Linux 2.6.33, <i>out_fd</i> must refer to a socket. Since Linux 2.6.33 it can be any file. If it's seekable, then <b>sendfile</b>() changes the file offset appropriately.</p> <h2>RETURN VALUE</h2>
<p>If the transfer was successful, the number of bytes written to <i>out_fd</i> is returned. Note that a successful call to <b>sendfile</b>() may write fewer bytes than requested; the caller should be prepared to retry the call if there were unsent bytes. See also NOTES.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Nonblocking I/O has been selected using <b>O_NONBLOCK</b> and the write would block.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The input file was not opened for reading or the output file was not opened for writing.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Bad address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Descriptor is not valid or locked, or an <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)-like operation is not available for <i>in_fd</i>, or <i>count</i> is negative.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>out_fd</i> has the <b>O_APPEND</b> flag set. This is not currently supported by <b>sendfile</b>().</dd> 
<dt><b>EIO</b></dt> 
<dd>Unspecified error while reading from <i>in_fd</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to read from <i>in_fd</i>.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd><i>count</i> is too large, the operation would result in exceeding the maximum size of either the input file or the output file.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd><i>offset</i> is not NULL but the input file is not seekable.</dd>
</dl> <h2>VERSIONS</h2>
<p>Other UNIX systems implement <b>sendfile</b>() with different semantics and prototypes. It should not be used in portable programs.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Linux 2.2, glibc 2.1.</p>
<p>In Linux 2.4 and earlier, <i>out_fd</i> could also refer to a regular file; this possibility went away in the Linux 2.6.x kernel series, but was restored in Linux 2.6.33.</p>
<p>The original Linux <b>sendfile</b>() system call was not designed to handle large file offsets. Consequently, Linux 2.4 added <b>sendfile64</b>(), with a wider type for the <i>offset</i> argument. The glibc <b>sendfile</b>() wrapper function transparently deals with the kernel differences.</p> <h2>NOTES</h2>
<p><b>sendfile</b>() will transfer at most 0x7ffff000 (2,147,479,552) bytes, returning the number of bytes actually transferred. (This is true on both 32-bit and 64-bit systems.)</p>
<p>If you plan to use <b>sendfile</b>() for sending files to a TCP socket, but need to send some header data in front of the file contents, you will find it useful to employ the <b>TCP_CORK</b> option, described in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), to minimize the number of packets and to tune performance.</p>
<p>Applications may wish to fall back to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) in the case where <b>sendfile</b>() fails with <b>EINVAL</b> or <b>ENOSYS</b>.</p>
<p>If <i>out_fd</i> refers to a socket or pipe with zero-copy support, callers must ensure the transferred portions of the file referred to by <i>in_fd</i> remain unmodified until the reader on the other end of <i>out_fd</i> has consumed the transferred data.</p>
<p>The Linux-specific <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) call supports transferring data between arbitrary file descriptors provided one (or both) of them is a pipe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2)</p>
