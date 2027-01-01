---
title: "shm_unlink(2)"
name: "shm_unlink"
section: "2"
letter: "s"
url: "/docs/linux/man/2-shm_unlink/"
description: "shm_open, shm_unlink – shared memory object operations"
---

<p><code>shm_open</code>, <code>shm_unlink</code> – shared memory object operations</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;fcntl.h&gt;
int
shm_open(const char *path, int flags, mode_t mode);
int
shm_unlink(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>shm_open</code>() system call opens (or optionally creates) a POSIX shared memory object named <var>path</var>. The <var>flags</var> argument contains a subset of the flags used by <a href="/docs/linux/man/2-open/">open</a>(2). An access mode of either <code>O_RDONLY</code> or <code>O_RDWR</code> must be included in <var>flags</var>. The optional flags <code>O_CREAT</code>, <code>O_EXCL</code>, and <code>O_TRUNC</code> may also be specified.</p>
<p>If <code>O_CREAT</code> is specified, then a new shared memory object named <var>path</var> will be created if it does not exist. In this case, the shared memory object is created with mode <var>mode</var> subject to the process' umask value. If both the <code>O_CREAT</code> and <code>O_EXCL</code> flags are specified and a shared memory object named <var>path</var> already exists, then <code>shm_open</code>() will fail with <code>EEXIST</code>.</p>
<p>Newly created objects start off with a size of zero. If an existing shared memory object is opened with <code>O_RDWR</code> and the <code>O_TRUNC</code> flag is specified, then the shared memory object will be truncated to a size of zero. The size of the object can be adjusted via <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2) and queried via <a href="/docs/linux/man/2-fstat/">fstat</a>(2).</p>
<p>The new descriptor is set to close during <a href="/docs/linux/man/2-execve/">execve</a>(2) system calls; see <a href="/docs/linux/man/2-close/">close</a>(2) and <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2).</p>
<p>As a FreeBSD extension, the constant <code>SHM_ANON</code> may be used for the <var>path</var> argument to <code>shm_open</code>(). In this case, an anonymous, unnamed shared memory object is created. Since the object has no name, it cannot be removed via a subsequent call to <code>shm_unlink</code>(). Instead, the shared memory object will be garbage collected when the last reference to the shared memory object is removed. The shared memory object may be shared with other processes by sharing the file descriptor via <a href="/docs/linux/man/2-fork/">fork</a>(2) or <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2). Attempting to open an anonymous shared memory object with <code>O_RDONLY</code> will fail with <code>EINVAL</code>. All other flags are ignored.</p>
<p>The <code>shm_unlink</code>() system call removes a shared memory object named <var>path</var>.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>shm_open</code>() returns a non-negative integer, and <code>shm_unlink</code>() returns zero. Both functions return -1 on failure, and set <var>errno</var> to indicate the error.</p> <h2>COMPATIBILITY</h2>
<p>The <var>path</var> argument does not necessarily represent a pathname (although it does in most other implementations). Two processes opening the same <var>path</var> are guaranteed to access the same shared memory object if and only if <var>path</var> begins with a slash (‘<code>/</code>’) character.</p>
<p>Only the <code>O_RDONLY</code>, <code>O_RDWR</code>, <code>O_CREAT</code>, <code>O_EXCL</code>, and <code>O_TRUNC</code> flags may be used in portable programs.</p>
<p>POSIX specifications state that the result of using <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), or <a href="/docs/linux/man/2-write/">write</a>(2) on a shared memory object, or on the descriptor returned by <code>shm_open</code>(), is undefined. However, the FreeBSD kernel implementation explicitly includes support for <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2).</p>
<p>FreeBSD also supports zero-copy transmission of data from shared memory objects with <a href="/docs/linux/man/2-sendfile/">sendfile</a>(2).</p>
<p>Neither shared memory objects nor their contents persist across reboots.</p>
<p>Writes do not extend shared memory objects, so <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2) must be called before any data can be written. See EXAMPLES.</p> <h2>EXAMPLES</h2>
<p>This example fails without the call to <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2):</p> <pre>        uint8_t buffer[getpagesize()];
        ssize_t len;
        int fd;

        fd = shm_open(SHM_ANON, O_RDWR | O_CREAT, 0600);
        if (fd &lt; 0)
                err(EX_OSERR, &quot;%s: shm_open&quot;, __func__);
        if (ftruncate(fd, getpagesize()) &lt; 0)
                err(EX_IOERR, &quot;%s: ftruncate&quot;, __func__);
        len = pwrite(fd, buffer, getpagesize(), 0);
        if (len &lt; 0)
                err(EX_IOERR, &quot;%s: pwrite&quot;, __func__);
        if (len != getpagesize())
                errx(EX_IOERR, &quot;%s: pwrite length mismatch&quot;, __func__);</pre> <h2>ERRORS</h2>
<p><code>shm_open</code>() fails with these error codes for these conditions:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A flag other than <code>O_RDONLY</code>, <code>O_RDWR</code>, <code>O_CREAT</code>, <code>O_EXCL</code>, or <code>O_TRUNC</code> was included in <var>flags</var>.</dd> 
<dt>[<code>EMFILE</code>]</dt> 
<dd>The process has already reached its limit for open file descriptors.</dd> 
<dt>[<code>ENFILE</code>]</dt> 
<dd>The system file table is full.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd><code>O_RDONLY</code> was specified while creating an anonymous shared memory object via <code>SHM_ANON</code>.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process' allocated address space.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The entire pathname exceeded 1023 characters.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>path</var> does not begin with a slash (‘<code>/</code>’) character.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd><code>O_CREAT</code> is specified and the named shared memory object does not exist.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd><code>O_CREAT</code> and <code>O_EXCL</code> are specified and the named shared memory object does exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The required permissions (for reading or reading and writing) are denied.</dd>
</dl>
<p><code>shm_unlink</code>() fails with these error codes for these conditions:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process' allocated address space.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The entire pathname exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named shared memory object does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The required permissions are denied. <code>shm_unlink</code>() requires write permission to the shared memory object.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-close/">close</a>(2), <a href="/docs/linux/man/2-fstat/">fstat</a>(2), <a href="/docs/linux/man/2-ftruncate/">ftruncate</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-munmap/">munmap</a>(2), <a href="/docs/linux/man/2-sendfile/">sendfile</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>shm_open</code>() and <code>shm_unlink</code>() functions are believed to conform to IEEE Std 1003.1b-1993 (“POSIX.1b”).</p> <h2>HISTORY</h2>
<p>The <code>shm_open</code>() and <code>shm_unlink</code>() functions first appeared in FreeBSD 4.3. The functions were reimplemented as system calls using shared memory objects directly rather than files in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>Garrett A. Wollman &lt;<a href="mailto:wollman@FreeBSD.org">wollman@FreeBSD.org</a>&gt; (C library support and this manual page)</p>
<p> <br/> Matthew Dillon &lt;<a href="mailto:dillon@FreeBSD.org">dillon@FreeBSD.org</a>&gt; (<code>MAP_NOSYNC</code>)</p>
