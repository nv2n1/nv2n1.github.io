---
title: "mandoc_malloc(3)"
name: "mandoc_malloc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mandoc_malloc/"
description: "mandoc_malloc, mandoc_realloc, mandoc_reallocarray, mandoc_calloc, mandoc_recallocarray, mandoc_strdup, mandoc_strndup, mandoc_asprintf – memory allocation function wrappers used in the mandoc library"
---

<p><code>mandoc_malloc</code>, <code>mandoc_realloc</code>, <code>mandoc_reallocarray</code>, <code>mandoc_calloc</code>, <code>mandoc_recallocarray</code>, <code>mandoc_strdup</code>, <code>mandoc_strndup</code>, <code>mandoc_asprintf</code> – memory allocation function wrappers used in the mandoc library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;mandoc_aux.h&gt;
void *
mandoc_malloc(size_t size);
void *
mandoc_realloc(void *ptr, size_t size);
void *
mandoc_reallocarray(void *ptr, size_t nmemb, size_t size);
void *
mandoc_calloc(size_t nmemb, size_t size);
void *
mandoc_recallocarray(void *ptr, size_t oldnmemb, size_t nmemb, size_t size);
char *
mandoc_strdup(const char *s);
char *
mandoc_strndup(const char *s, size_t maxlen);
int
mandoc_asprintf(char **ret, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions call the libc functions of the same names, passing through their return values when successful. In case of failure, they do not return, but instead call <a href="/docs/linux/man/3-err/">err</a>(3). They can be used both internally by any code in the mandoc libraries and externally by programs using that library, for example <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), <a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8), and man.cgi(8).</p>
<p>The function <code>mandoc_malloc</code>() allocates one new object, leaving the memory uninitialized. The functions <code>mandoc_realloc</code>(), <code>mandoc_reallocarray</code>(), and <code>mandoc_recallocarray</code>() change the size of an existing object or array, possibly moving it. When shrinking the size, existing data is truncated; when growing, only <code>mandoc_recallocarray</code>() initializes the new elements to zero. The function <code>mandoc_calloc</code>() allocates a new array, initializing it to zero.</p>
<p>The argument <var>size</var> is the size of each object. The argument <var>nmemb</var> is the new number of objects in the array. The argument <var>oldnmemb</var> is the number of objects in the array before the call. The argument <var>ptr</var> is a pointer to the existing object or array to be resized; if it is <code>NULL</code>, a new object or array is allocated.</p>
<p>The functions <code>mandoc_strdup</code>() and <code>mandoc_strndup</code>() copy a string into newly allocated memory. For <code>mandoc_strdup</code>(), the string pointed to by <var>s</var> needs to be NUL-terminated. For <code>mandoc_strndup</code>(), at most <var>maxlen</var> bytes are copied. The function <code>mandoc_asprintf</code>() writes output formatted according to <var>format</var> into newly allocated memory and returns a pointer to the result in <var>ret</var>. For all three string functions, the result is always NUL-terminated.</p>
<p>When the objects and strings are no longer needed, the pointers returned by these functions can be passed to <a href="/docs/linux/man/3-free/">free</a>(3).</p> <h2>RETURN VALUES</h2>
<p>The function <code>mandoc_asprintf</code>() always returns the number of characters written, excluding the final NUL byte. It never returns -1.</p>
<p>The other functions always return a valid pointer; they never return <code>NULL</code>.</p> <h2>FILES</h2>
<p>These functions are implemented in mandoc_aux.c.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-asprintf/">asprintf</a>(3), <a href="/docs/linux/man/3-err/">err</a>(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-strdup/">strdup</a>(3)</p> <h2>STANDARDS</h2>
<p>The functions <code>malloc</code>(), <code>realloc</code>(), and <code>calloc</code>() are required by ANSI X3.159-1989 (“ANSI C89”). The functions <code>strdup</code>() and <code>strndup</code>() are required by IEEE Std 1003.1-2008 (“POSIX.1”). The function <code>asprintf</code>() is a widespread extension that first appeared in the GNU C library.</p>
<p>The function <code>reallocarray</code>() is an extension that first appeared in OpenBSD 5.6, and <code>recallocarray</code>() in OpenBSD 6.1. If these two are not provided by the operating system, the mandoc build system uses bundled portable implementations.</p> <h2>HISTORY</h2>
<p>The functions <code>mandoc_malloc</code>(), <code>mandoc_realloc</code>(), <code>mandoc_calloc</code>(), and <code>mandoc_strdup</code>() have been available since mandoc 1.9.12, <code>mandoc_strndup</code>() since 1.11.5, <code>mandoc_asprintf</code>() since 1.12.4, <code>mandoc_reallocarray</code>() since 1.13.0, and <code>mandoc_recallocarray</code>() since 1.14.2.</p> <h2>AUTHORS</h2>
<p>Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; <br/> Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;</p>
