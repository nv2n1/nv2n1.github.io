---

title: "isfdtype(3)"
name: "isfdtype"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isfdtype/"
description: "isfdtype – test file type of a file descriptor"
---

<p>isfdtype – test file type of a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
#include &lt;sys/socket.h&gt;
int isfdtype(int fd, int fdtype);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>isfdtype():</p><pre><code>    Since glibc 2.20:
        _DEFAULT_SOURCE
    Before glibc 2.20:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>isfdtype</b>() function tests whether the file descriptor <i>fd</i> refers to a file of type <i>fdtype</i>. The <i>fdtype</i> argument specifies one of the <b>S_IF*</b> constants defined in <i>&lt;sys/stat.h&gt;</i> and documented in <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) (e.g., <b>S_IFREG</b>).</p> <h2>RETURN VALUE</h2>
<p>The <b>isfdtype</b>() function returns 1 if the file descriptor <i>fd</i> is of type <i>fdtype</i> and 0 if it is not. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <b>isfdtype</b>() function can fail with any of the same errors as <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2).</p> <h2>VERSIONS</h2>
<p>Portable applications should use <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2) instead.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>It appeared in the draft POSIX.1g standard. It is present on OpenBSD and Tru64 UNIX (where the required header file in both cases is just <i>&lt;sys/stat.h&gt;</i>, as shown in the POSIX.1g draft).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2)</p>
