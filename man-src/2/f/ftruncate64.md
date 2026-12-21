---

title: "ftruncate64(2)"
name: "ftruncate64"
section: "2"
letter: "f"
url: "/docs/linux/man/2-ftruncate64/"
description: "truncate, ftruncate – truncate a file to a specified length"
---

<p>truncate, ftruncate – truncate a file to a specified length</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int truncate(const char *path, off_t length);
int ftruncate(int fd, off_t length);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>truncate():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><p>ftruncate():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.3.5: */ _POSIX_C_SOURCE &gt;= 200112L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>truncate</b>() and <b>ftruncate</b>() functions cause the regular file named by <i>path</i> or referenced by <i>fd</i> to be truncated to a size of precisely <i>length</i> bytes.</p>
<p>If the file previously was larger than this size, the extra data is lost. If the file previously was shorter, it is extended, and the extended part reads as null bytes ('\0').</p>
<p>The file offset is not changed.</p>
<p>If the size changed, then the st_ctime and st_mtime fields (respectively, time of last status change and time of last modification; see <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)) for the file are updated, and the set-user-ID and set-group-ID mode bits may be cleared.</p>
<p>With <b>ftruncate</b>(), the file must be open for writing; with <b>truncate</b>(), the file must be writable.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>For <b>truncate</b>():</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for a component of the path prefix, or the named file is not writable by the user. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The argument <i>path</i> points outside the process's allocated address space.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>The argument <i>length</i> is larger than the maximum file size. (XSI)</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is not enough space left on the device for extending the file size to the given <i>length</i>.</dd> 
<dt><b>EINTR</b></dt> 
<dd>While blocked waiting to complete, the call was interrupted by a signal handler; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) and <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The argument <i>length</i> is negative or larger than the maximum file size.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred updating the inode.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>The named file is a directory.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire pathname exceeded 1023 characters.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The named file does not exist.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The underlying filesystem does not support extending a file beyond its current size.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The operation was prevented by a file seal; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd> 
<dt><b>EROFS</b></dt> 
<dd>The named file resides on a read-only filesystem.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>The file is an executable file that is being executed.</dd>
</dl>
<p>For <b>ftruncate</b>() the same errors apply, but instead of things that can be wrong with <i>path</i>, we now have things that can be wrong with the file descriptor, <i>fd</i>:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EBADF</b> or <b>EINVAL</b></dt> 
<dd><i>fd</i> is not open for writing.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> does not reference a regular file or a POSIX shared memory object.</dd> 
<dt><b>EINVAL</b> or <b>EBADF</b></dt> 
<dd>The file descriptor <i>fd</i> is not open for writing. POSIX permits, and portable applications should handle, either error for this case. (Linux produces <b>EINVAL</b>.)</dd>
</dl> <h2>VERSIONS</h2>
<p>The details in DESCRIPTION are for XSI-compliant systems. For non-XSI-compliant systems, the POSIX standard allows two behaviors for <b>ftruncate</b>() when <i>length</i> exceeds the file length (note that <b>truncate</b>() is not specified at all in such an environment): either returning an error, or extending the file. Like most UNIX implementations, Linux follows the XSI requirement when dealing with native filesystems. However, some nonnative filesystems do not permit <b>truncate</b>() and <b>ftruncate</b>() to be used to extend a file beyond its current length: a notable example on Linux is VFAT.</p>
<p>On some 32-bit architectures, the calling signature for these system calls differ, for the reasons described in <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.2BSD.</p>
<p>The original Linux <b>truncate</b>() and <b>ftruncate</b>() system calls were not designed to handle large file offsets. Consequently, Linux 2.4 added <b>truncate64</b>() and <b>ftruncate64</b>() system calls that handle large files. However, these details can be ignored by applications using glibc, whose wrapper functions transparently employ the more recent system calls where they are available.</p> <h2>NOTES</h2>
<p><b>ftruncate</b>() can also be used to set the size of a POSIX shared memory object; see <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3).</p> <h2>BUGS</h2>
<p>A header file bug in glibc 2.12 meant that the minimum value of <b>_POSIX_C_SOURCE</b> required to expose the declaration of <b>ftruncate</b>() was 200809L instead of 200112L. This has been fixed in later glibc versions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-truncate/">truncate</a></b>(1), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>
