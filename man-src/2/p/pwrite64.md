---

title: "pwrite64(2)"
name: "pwrite64"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pwrite64/"
description: "pread, pwrite – read from or write to a file descriptor at a given offset"
---

<p>pread, pwrite – read from or write to a file descriptor at a given offset</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
ssize_t pread(size_t count;
              int fd, void buf[count], size_t count,
              off_t offset);
ssize_t pwrite(size_t count;
              int fd, const void buf[count], size_t count,
              off_t offset);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pread(), pwrite():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p><b>pread</b>() reads up to <i>count</i> bytes from file descriptor <i>fd</i> at offset <i>offset</i> (from the start of the file) into the buffer starting at <i>buf</i>. The file offset is not changed.</p>
<p><b>pwrite</b>() writes up to <i>count</i> bytes from the buffer starting at <i>buf</i> to the file descriptor <i>fd</i> at offset <i>offset</i>. The file offset is not changed.</p>
<p>The file referenced by <i>fd</i> must be capable of seeking.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pread</b>() returns the number of bytes read (a return of zero indicates end of file) and <b>pwrite</b>() returns the number of bytes written.</p>
<p>Note that it is not an error for a successful call to transfer fewer bytes than requested (see <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2)).</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>pread</b>() can fail and set <i>errno</i> to any error specified for <b><a href="/docs/linux/man/2-read/">read</a></b>(2) or <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2). <b>pwrite</b>() can fail and set <i>errno</i> to any error specified for <b><a href="/docs/linux/man/2-write/">write</a></b>(2) or <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>Added in Linux 2.1.60; the entries in the i386 system call table were added in Linux 2.1.69. C library support (including emulation using <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) on older kernels without the system calls) was added in glibc 2.1.</p> <h3>C library/kernel differences</h3>
<p>On Linux, the underlying system calls were renamed in Linux 2.6: <b>pread</b>() became <b>pread64</b>(), and <b>pwrite</b>() became <b>pwrite64</b>(). The system call numbers remained the same. The glibc <b>pread</b>() and <b>pwrite</b>() wrapper functions transparently deal with the change.</p>
<p>On some 32-bit architectures, the calling signature for these system calls differ, for the reasons described in <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>NOTES</h2>
<p>The <b>pread</b>() and <b>pwrite</b>() system calls are especially useful in multithreaded applications. They allow multiple threads to perform I/O on the same file descriptor without being affected by changes to the file offset by other threads.</p> <h2>BUGS</h2>
<p>POSIX requires that opening a file with the <b>O_APPEND</b> flag should have no effect on the location at which <b>pwrite</b>() writes data. However, on Linux, if a file is opened with <b>O_APPEND</b>, <b>pwrite</b>() appends data to the end of the file, regardless of the value of <i>offset</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-readv/">readv</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2)</p>
