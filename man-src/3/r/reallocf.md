---
title: "reallocf(3)"
name: "reallocf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reallocf/"
description: "reallocf – general purpose memory allocation functions"
---

<p><code>reallocf</code> – general purpose memory allocation functions</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;stdlib.h&gt; (See libbsd(7)
    for include usage.)
  
  void *
  
  reallocf(void
    *ptr, size_t
  size);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>reallocf</code>() function changes the size of the previously allocated memory referenced by <var>ptr</var> to <var>size</var> bytes. The contents of the memory are unchanged up to the lesser of the new and old sizes. If the new size is larger, the contents of the newly allocated portion of the memory are undefined. Upon success, the memory referenced by <var>ptr</var> is freed and a pointer to the newly allocated memory is returned. Note that <code>reallocf</code>() may move the memory allocation, resulting in a different return value than <var>ptr</var>. If <var>ptr</var> is <code>NULL</code>, the <code>reallocf</code>() function behaves identically to <code>malloc</code>() for the specified size. Upon failure, when the requested memory cannot be allocated, the passed pointer is freed to ease the problems with traditional coding styles for <code>reallocf</code>() causing memory leaks in libraries.</p> <h2>RETURN VALUES</h2>
<p>The <code>reallocf</code>() function returns a pointer, possibly identical to <var>ptr</var>, to the allocated memory if successful; otherwise a <code>NULL</code> pointer is returned, and <var>errno</var> is set to <code>ENOMEM</code> if the error was the result of an allocation failure. The buffer is deallocated in this case.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-brk/">brk</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/3-alloca/">alloca</a>(3), <a href="/docs/linux/man/3-calloc/">calloc</a>(3), <a href="/docs/linux/man/3-free/">free</a>(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a>(3), <a href="/docs/linux/man/3-realloc/">realloc</a>(3),</p> <h2>HISTORY</h2>
<p>The <code>reallocf</code>() function first appeared in FreeBSD 3.0.</p>
