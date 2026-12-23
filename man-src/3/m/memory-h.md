---
title: "memory.h(3)"
name: "memory-h"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memory-h/"
description: "memory.h – memory operations"
---

<p>memory.h – memory operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;memory.h&gt;</code></pre><h2>DESCRIPTION</h2> <h3>Write</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-bzero/">bzero</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-memset/">memset</a></b>(3)</dt> 
 
<dt><b>memset_explicit</b>(3)</dt> 

</dl> <h3>Copy</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-memccpy/">memccpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3)</dt> 

</dl> <h3>Catenate</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3)</dt> 

</dl> <h3>Duplicate</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strndupa/">strndupa</a></b>(3)</dt> 

</dl> <h3>Compare</h3>
<dl> 
<dt><b>memeq</b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-memcmp/">memcmp</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strncmp/">strncmp</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strncasecmp/">strncasecmp</a></b>(3)</dt> 

</dl> <h3>Search</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-memchr/">memchr</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-memrchr/">memrchr</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-memmem/">memmem</a></b>(3)</dt> 

</dl> <h2>VERSIONS</h2>
<p>In some systems (Illumos), <i>&lt;memory.h&gt;</i> contains only a few of these functions, and thus <i>&lt;string.h&gt;</i> is needed.</p> <h2>STANDARDS</h2>
<p>BSD.</p>
<p>These functions are also provided in <i>&lt;string.h&gt;</i>, as specified by ISO C. This is a historic mistake maintained for compatibility reasons; these functions aren't string APIs.</p> <h2>HISTORY</h2>
<p>SVr1, 4.3BSD.</p>
<p>System V (1983) introduced an initial set of mem* functions in a <i>&lt;memory.h&gt;</i> header file. 4.3BSD (1986) adopted them.</p>
<p>SVID Issue 1 (1985) standardized this header file, but stated that the functions would be moved to <i>&lt;string.h&gt;</i>.</p>
<p>XPG Issue 3 (1989) listed <i>&lt;memory.h&gt;</i> as WITHDRAWN, and stated that the functions had been moved to <i>&lt;string.h&gt;</i>.</p>
<p>C89 didn't standardize this header file and instead specified all these functions in <i>&lt;string.h&gt;</i>.</p>
<p>This merge of header files has historically confused programmers about the real purpose of these functions.</p>
<p>Most C libraries, including the BSDs, glibc, musl, Bionic, and Illumos continue to provide <i>&lt;memory.h&gt;.</i></p>
<p>gnulib doesn't provide it, though, and instead uses <i>&lt;string.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3), <b>string_copying</b>(7)</p>
