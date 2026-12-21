---

title: "fdatasync(2)"
name: "fdatasync"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fdatasync/"
description: "fsync, fdatasync – synchronize a file's in-core state with storage device"
---

<p>fsync, fdatasync – synchronize a file's in-core state with storage device</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int fsync(int fd);
int fdatasync(int fd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>fsync():
    glibc 2.16 and later:
        No feature test macros need be defined
    glibc up to and including 2.15:
        _BSD_SOURCE || _XOPEN_SOURCE
            || /* Since glibc 2.8: */ _POSIX_C_SOURCE &gt;= 200112L</code></pre><p>fdatasync():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p><b>fsync</b>() transfers (&quot;flushes&quot;) all modified in-core data of (i.e., modified buffer cache pages for) the file referred to by the file descriptor <i>fd</i> to the disk device (or other permanent storage device) so that all changed information can be retrieved even if the system crashes or is rebooted. This includes writing through or flushing a disk cache if present. The call blocks until the device reports that the transfer has completed.</p>
<p>As well as flushing the file data, <b>fsync</b>() also flushes the metadata information associated with the file (see <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)).</p>
<p>Calling <b>fsync</b>() does not necessarily ensure that the entry in the directory containing the file has also reached disk. For that an explicit <b>fsync</b>() on a file descriptor for the directory is also needed.</p>
<p><b>fdatasync</b>() is similar to <b>fsync</b>(), but does not flush modified metadata unless that metadata is needed in order to allow a subsequent data retrieval to be correctly handled. For example, changes to <i>st_atime</i> or <i>st_mtime</i> (respectively, time of last access and time of last modification; see <b><a href="/docs/linux/man/7-inode/">inode</a></b>(7)) do not require flushing because they are not necessary for a subsequent data read to be handled correctly. On the other hand, a change to the file size (<i>st_size</i>, as made by say <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2)), would require a metadata flush.</p>
<p>The aim of <b>fdatasync</b>() is to reduce disk activity for applications that do not require all metadata to be synchronized with the disk.</p> <h2>RETURN VALUE</h2>
<p>On success, these system calls return zero. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid open file descriptor.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The function was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>An error occurred during synchronization. This error may relate to data written to some other file descriptor on the same file. Since Linux 4.13, errors from write-back will be reported to all file descriptors that might have written the data which triggered the error. Some filesystems (e.g., NFS) keep close track of which data came through which file descriptor, and give more precise reporting. Other filesystems (e.g., most local filesystems) will report errors to all file descriptors that were open on the file when the error was recorded.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>Disk space was exhausted while synchronizing.</dd> 
<dt><b>EROFS</b></dt> 
 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is bound to a special file (e.g., a pipe, FIFO, or socket) which does not support synchronization.</dd> 
<dt><b>ENOSPC</b></dt> 
 
<dt><b>EDQUOT</b></dt> 
<dd><i>fd</i> is bound to a file on NFS or another filesystem which does not allocate space at the time of a <b><a href="/docs/linux/man/2-write/">write</a></b>(2) system call, and some previous write failed due to insufficient storage space.</dd>
</dl> <h2>VERSIONS</h2>
<p>On POSIX systems on which <b>fdatasync</b>() is available, <b>_POSIX_SYNCHRONIZED_IO</b> is defined in <i>&lt;unistd.h&gt;</i> to a value greater than 0. (See also <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).)</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>fsync</b>()</dt> 
<dd>4.2BSD, SUSv1, POSIX.1-1996.</dd> 
<dt><b>fdatasync</b>()</dt> 
<dd>POSIX.1-1996.</dd>
</dl>
<p>In Linux 2.2 and earlier, <b>fdatasync</b>() is equivalent to <b>fsync</b>(), and so has no performance advantage.</p>
<p>The <b>fsync</b>() implementations in older kernels and lesser used filesystems do not know how to flush disk caches. In these cases disk caches need to be disabled using <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8) or <b><a href="/docs/linux/man/8-sdparm/">sdparm</a></b>(8) to guarantee safe operation.</p>
<p>Under AT&amp;T UNIX System V Release 4 <i>fd</i> needs to be opened for writing. This is by itself incompatible with the original BSD interface and forbidden by POSIX, but nevertheless survives in HP-UX and AIX.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sync/">sync</a></b>(1), <b><a href="/docs/linux/man/2-bdflush/">bdflush</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2), <b><a href="/docs/linux/man/2-pwritev/">pwritev</a></b>(2), <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2), <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3), <b><a href="/docs/linux/man/8-hdparm/">hdparm</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
