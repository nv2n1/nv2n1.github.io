---
title: "posix_madvise(3)"
name: "posix_madvise"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_madvise/"
description: "posix_madvise – give advice about patterns of memory usage"
---

<p>posix_madvise – give advice about patterns of memory usage</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int posix_madvise(size_t size;
                  void addr[size], size_t size, int advice);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>posix_madvise():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>posix_madvise</b>() function allows an application to advise the system about its expected patterns of usage of memory in the address range starting at <i>addr</i> and continuing for <i>size</i> bytes. The system is free to use this advice in order to improve the performance of memory accesses (or to ignore the advice altogether), but calling <b>posix_madvise</b>() shall not affect the semantics of access to memory in the specified range.</p>
<p>The <i>advice</i> argument is one of the following:</p>
<dl> 
<dt><b>POSIX_MADV_NORMAL</b></dt> 
<dd>The application has no special advice regarding its memory usage patterns for the specified address range. This is the default behavior.</dd> 
<dt><b>POSIX_MADV_SEQUENTIAL</b></dt> 
<dd>The application expects to access the specified address range sequentially, running from lower addresses to higher addresses. Hence, pages in this region can be aggressively read ahead, and may be freed soon after they are accessed.</dd> 
<dt><b>POSIX_MADV_RANDOM</b></dt> 
<dd>The application expects to access the specified address range randomly. Thus, read ahead may be less useful than normally.</dd> 
<dt><b>POSIX_MADV_WILLNEED</b></dt> 
<dd>The application expects to access the specified address range in the near future. Thus, read ahead may be beneficial.</dd> 
<dt><b>POSIX_MADV_DONTNEED</b></dt> 
<dd>The application expects that it will not access the specified address range in the near future.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>posix_madvise</b>() returns 0. On failure, it returns a positive error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>addr</i> is not a multiple of the system page size or <i>size</i> is negative.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>advice</i> is invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Addresses in the specified range are partially or completely outside the caller's address space.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1 permits an implementation to generate an error if <i>size</i> is 0. On Linux, specifying <i>size</i> as 0 is permitted (as a successful no-op).</p>
<p>In glibc, this function is implemented using <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2). However, since glibc 2.6, <b>POSIX_MADV_DONTNEED</b> is treated as a no-op, because the corresponding <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) value, <b>MADV_DONTNEED</b>, has destructive semantics.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2. POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2)</p>
