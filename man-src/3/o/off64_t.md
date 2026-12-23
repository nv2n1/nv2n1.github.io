---
title: "off64_t(3)"
name: "off64_t"
section: "3"
letter: "o"
url: "/docs/linux/man/3-off64_t/"
description: "off_t, off64_t, loff_t – file sizes"
---

<p>off_t, off64_t, loff_t – file sizes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
typedef /* ... */  off_t;
#define _LARGEFILE64_SOURCE
#include &lt;sys/types.h&gt;
typedef /* ... */  off64_t [[deprecated]];
#define _GNU_SOURCE
#include &lt;sys/types.h&gt;
typedef /* ... */  loff_t;</code></pre><h2>DESCRIPTION</h2>
<p><i>off_t</i> is used for describing file sizes. It is a signed integer type.</p>
<p><i>off64_t</i> is a 64-bit version of the type, used in glibc.</p>
<p><i>loff_t</i> is a 64-bit version of the type, introduced by the Linux kernel.</p> <h2>STANDARDS</h2>
<dl> 
<dt><i>off_t</i></dt> 
<dd>POSIX.1-2024.</dd> 
<dt><i>off64_t</i></dt> 
<dd>None.</dd> 
<dt><i>loff_t</i></dt> 
<dd>Linux.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><i>off_t</i></dt> 
<dd>POSIX.1-1988.</dd> 
<dt><i>off64_t</i></dt> 
<dd>Large File Summit (LFS).</dd>
</dl>
<p><i>&lt;aio.h&gt;</i> and <i>&lt;stdio.h&gt;</i> define <i>off_t</i> since POSIX.1-2008.</p> <h2>NOTES</h2>
<p>On some architectures, the width of <i>off_t</i> can be controlled with the feature test macro <b>_FILE_OFFSET_BITS</b>.</p>
<p>The following headers also provide <i>off_t</i>: <i>&lt;aio.h&gt;</i>, <i>&lt;fcntl.h&gt;</i>, <i>&lt;stdio.h&gt;</i>, <i>&lt;sys/mman.h&gt;</i>, <i>&lt;sys/stat.h&gt;</i>, and <i>&lt;unistd.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2), <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2), <b><a href="/docs/linux/man/2-readahead/">readahead</a></b>(2), <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2), <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), <b><a href="/docs/linux/man/3-fseeko/">fseeko</a></b>(3), <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
