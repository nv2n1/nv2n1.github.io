---

title: "getpagesize(2)"
name: "getpagesize"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getpagesize/"
description: "getpagesize – get memory page size"
---

<p>getpagesize – get memory page size</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getpagesize(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getpagesize():</p><pre><code>    Since glibc 2.20:
        _DEFAULT_SOURCE || ! (_POSIX_C_SOURCE &gt;= 200112L)
    glibc 2.12 to glibc 2.19:
        _BSD_SOURCE || ! (_POSIX_C_SOURCE &gt;= 200112L)
    Before glibc 2.12:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>getpagesize</b>() returns the number of bytes in a memory page, where &quot;page&quot; is a fixed-length block, the unit for memory allocation and file mapping performed by <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</p> <h2>VERSIONS</h2>
<p>A user program should not hard-code a page size, neither as a literal nor using the <b>PAGE_SIZE</b> macro, because some architectures support multiple page sizes.</p>
<p>This manual page is in section 2 because Alpha, SPARC, and SPARC64 all have a Linux system call <b>getpagesize</b>() though other architectures do not, and use the ELF auxiliary vector instead.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.2BSD, SVr4, SUSv1. In SUSv2 the <b>getpagesize</b>() call was labeled LEGACY, and it was removed in POSIX.1-2001.</p>
<p>glibc 2.0 returned a constant even on architectures with multiple page sizes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)</p>
