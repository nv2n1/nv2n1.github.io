---

title: "syncfs(2)"
name: "syncfs"
section: "2"
letter: "s"
url: "/docs/linux/man/2-syncfs/"
description: "sync, syncfs – commit filesystem caches to disk"
---

<p>sync, syncfs – commit filesystem caches to disk</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
void sync(void);
int syncfs(int fd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sync():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><p>syncfs():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>sync</b>() causes all pending modifications to filesystem metadata and cached file data to be written to the underlying filesystems.</p>
<p><b>syncfs</b>() is like <b>sync</b>(), but synchronizes just the filesystem containing file referred to by the open file descriptor <i>fd</i>.</p> <h2>RETURN VALUE</h2>
<p><b>syncfs</b>() returns 0 on success; on error, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p><b>sync</b>() is always successful.</p>
<p><b>syncfs</b>() can fail for at least the following reasons:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EIO</b></dt> 
<dd>An error occurred during synchronization. This error may relate to data written to any file on the filesystem, or on metadata related to the filesystem itself.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>Disk space was exhausted while synchronizing.</dd> 
<dt><b>ENOSPC</b></dt> 
 
<dt><b>EDQUOT</b></dt> 
<dd>Data was written to a file on NFS or another filesystem which does not allocate space at the time of a <b><a href="/docs/linux/man/2-write/">write</a></b>(2) system call, and some previous write failed due to insufficient storage space.</dd>
</dl> <h2>VERSIONS</h2>
<p>According to the standard specification (i.e., POSIX.1), <b>sync</b>() schedules the writes, but may return before the actual writing is done. However Linux waits for I/O completions, and thus <b>sync</b>() or <b>syncfs</b>() provide the same guarantees as <b>fsync</b>() called on every file in the system or filesystem respectively.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>sync</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>syncfs</b>()</dt> 
<dd>Linux.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>sync</b>()</dt> 
<dd>POSIX.1-2001, SVr4, 4.3BSD.</dd> 
<dt><b>syncfs</b>()</dt> 
<dd>Linux 2.6.39, glibc 2.14.</dd>
</dl>
<p>Since glibc 2.2.2, the Linux prototype for <b>sync</b>() is as listed above, following the various standards. In glibc 2.2.1 and earlier, it was &quot;int sync(void)&quot;, and <b>sync</b>() always returned 0.</p>
<p>In mainline kernel versions prior to Linux 5.8, <b>syncfs</b>() will fail only when passed a bad file descriptor (<b>EBADF</b>). Since Linux 5.8, <b>syncfs</b>() will also report an error if one or more inodes failed to be written back since the last <b>syncfs</b>() call.</p> <h2>BUGS</h2>
<p>Before Linux 1.3.20, Linux did not wait for I/O to complete before returning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sync/">sync</a></b>(1), <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2)</p>
