---
title: "posix_fallocate(3)"
name: "posix_fallocate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_fallocate/"
description: "posix_fallocate – allocate file space"
---

<p>posix_fallocate – allocate file space</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int posix_fallocate(int fd, off_t offset, off_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>posix_fallocate():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>posix_fallocate</b>() ensures that disk space is allocated for the file referred to by the file descriptor <i>fd</i> for the bytes in the range starting at <i>offset</i> and continuing for <i>size</i> bytes. After a successful call to <b>posix_fallocate</b>(), subsequent writes to bytes in the specified range are guaranteed not to fail because of lack of disk space.</p>
<p>If the size of the file is less than <i>offset</i>+<i>size</i>, then the file is increased to this size; otherwise the file size is left unchanged.</p> <h2>RETURN VALUE</h2>
<p><b>posix_fallocate</b>() returns zero on success, or an error number on failure. Note that <i>errno</i> is not set.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor, or is not opened for writing.</dd> 
<dt><b>EFBIG</b></dt> 
<dd><i>offset+size</i> exceeds the maximum file size.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during execution.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>offset</i> was less than 0, or <i>size</i> was less than or equal to 0, or the underlying filesystem does not support the operation.</dd> 
<dt><b>ENODEV</b></dt> 
<dd><i>fd</i> does not refer to a regular file.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is not enough space left on the device containing the file referred to by <i>fd</i>.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The filesystem containing the file referred to by <i>fd</i> does not support this operation. This error code can be returned by C libraries that don't perform the emulation shown in CAVEATS, such as musl libc.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd><i>fd</i> refers to a pipe.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>posix_fallocate ()</td> <td>Thread safety</td> <td>MT-Safe (but see CAVEATS)</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1.94. POSIX.1-2001</p>
<p>POSIX.1-2008 says that an implementation <i>shall</i> give the <b>EINVAL</b> error if <i>size</i> was 0, or <i>offset</i> was less than 0. POSIX.1-2001 says that an implementation <i>shall</i> give the <b>EINVAL</b> error if <i>size</i> is less than 0, or <i>offset</i> was less than 0, and <i>may</i> give the error if <i>size</i> equals zero.</p> <h2>CAVEATS</h2>
<p>In the glibc implementation, <b>posix_fallocate</b>() is implemented using the <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) system call, which is MT-safe. If the underlying filesystem does not support <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2), then the operation is emulated with the following caveats:</p>
<dl> 
<dt>•</dt> 
<dd>The emulation is inefficient.</dd> 
<dt>•</dt> 
<dd>There is a race condition where concurrent writes from another thread or process could be overwritten with null bytes.</dd> 
<dt>•</dt> 
<dd>There is a race condition where concurrent file size increases by another thread or process could result in a file whose size is smaller than expected.</dd> 
<dt>•</dt> 
<dd>If <i>fd</i> has been opened with the <b>O_APPEND</b> or <b>O_WRONLY</b> flags, the function fails with the error <b>EBADF</b>.</dd>
</dl>
<p>In general, the emulation is not MT-safe. On Linux, applications may use <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) if they cannot tolerate the emulation caveats. In general, this is only recommended if the application plans to terminate the operation if <b>EOPNOTSUPP</b> is returned, otherwise the application itself will need to implement a fallback with all the same problems as the emulation provided by glibc.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fallocate/">fallocate</a></b>(1), <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2)</p>
