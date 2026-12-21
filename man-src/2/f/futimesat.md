---

title: "futimesat(2)"
name: "futimesat"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futimesat/"
description: "futimesat – change timestamps of a file relative to a directory file descriptor"
---

<p>futimesat – change timestamps of a file relative to a directory file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;            /* Definition of AT_* constants */
#include &lt;sys/time.h&gt;
[[deprecated]] int futimesat(int dirfd, const char *path,
                             const struct timeval times[2]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>futimesat():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This system call is obsolete. Use <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2) instead.</p>
<p>The <b>futimesat</b>() system call operates in exactly the same way as <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), except for the differences described in this manual page.</p>
<p>If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (rather than relative to the current working directory of the calling process, as is done by <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2) for a relative pathname).</p>
<p>If <i>path</i> is relative and <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process (like <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2)).</p>
<p>If <i>path</i> is absolute, then <i>dirfd</i> is ignored. (See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why the <i>dirfd</i> argument is useful.)</p> <h2>RETURN VALUE</h2>
<p>On success, <b>futimesat</b>() returns a 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The same errors that occur for <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2) can also occur for <b>futimesat</b>(). The following additional errors can occur for <b>futimesat</b>():</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>path</i> is relative and <i>dirfd</i> is a file descriptor referring to a file other than a directory.</dd>
</dl> <h2>VERSIONS</h2> <h3>glibc</h3>
<p>If <i>path</i> is NULL, then the glibc <b>futimesat</b>() wrapper function updates the times for the file referred to by <i>dirfd</i>.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Linux 2.6.16, glibc 2.4.</p>
<p>It was implemented from a specification that was proposed for POSIX.1, but that specification was replaced by the one for <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2).</p>
<p>A similar system call exists on Solaris.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2), <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), <b><a href="/docs/linux/man/3-futimes/">futimes</a></b>(3), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7)</p>
