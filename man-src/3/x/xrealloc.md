---
title: "xrealloc(3)"
name: "xrealloc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrealloc/"
description: "xmalloc, xrealloc, xfree, xstrdup, xmemdup, memdup – memory allocation functions for Publib"
---

<p>xmalloc, xrealloc, xfree, xstrdup, xmemdup, memdup – memory allocation functions for Publib</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *xmalloc(size_t bytes);
void *xrealloc(void *ptr, size_t bytes);
void xfree(void *ptr);
char *xstrdup(const char *string);
void *memdup(const void *mem, size_t bytes);
void *xmemdup(const void *mem, size_t bytes);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are utility functions for memory allocation from the publib library. <i>xmalloc</i>, <i>xrealloc</i>, and <i>xfree</i> are error checking versions of the standard library routines <i>malloc</i>, <i>realloc</i>, and <i>free</i>, respectively. They are guaranteed to never return unless there was no problem: if, for example, <i>xmalloc</i> is unable to allocate the requested amount of memory, it prints an error message and terminates the program. Hence, the caller does not need to check for a NULL return value, and the code that calls these functions is simpler due to the lack of error checks.</p>
<p>Similarly, <i>xstrdup</i> is an error checking version of the common (though not standard) <i>strdup</i> routine, which creates a duplicate of a string by allocating memory for the copy with <i>malloc</i>. (For systems that lack <i>strdup</i>, publib provides one in its portability module; it is always declared in &lt;publib.h&gt;.)</p>
<p><i>memdup</i> is similar to <i>strdup</i>, it creates a copy of an arbitrary memory area (the arguments are a pointer to the beginning of the area, and its size) by allocating memory for the copy with <i>malloc</i>. <i>xmemdup</i> is its error checking version.</p> <h2>NOTE</h2>
<p><i>xmalloc</i> and <i>xrealloc</i> treat a request to allocate a block of 0 bytes as an error. <i>xrealloc</i> will allow its first argument to be NULL.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-strdup/">strdup</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
