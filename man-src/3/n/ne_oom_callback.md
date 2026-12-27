---
title: "ne_oom_callback(3)"
name: "ne_oom_callback"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_oom_callback/"
description: "ne_malloc, ne_calloc, ne_realloc, ne_strdup, ne_strndup, ne_oom_callback – memory allocation wrappers"
---

<p>ne_malloc, ne_calloc, ne_realloc, ne_strdup, ne_strndup, ne_oom_callback – memory allocation wrappers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_alloc.h&gt;
void *ne_malloc(size_t size);
void *ne_calloc(size_t size);
void *ne_realloc(void *size, size_t len);
char *ne_strdup(const char *s);
char *ne_strndup(const char *s, size_t size);
void ne_oom_callback(void (*callback)(void));</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>ne_malloc</b>, <b>ne_calloc</b>, <b>ne_realloc</b>, <b>ne_strdup</b> and <b>ne_strdnup</b> provide wrappers for the equivalent functions in the standard C library. The wrappers provide the extra guarantee that if the C library equivalent returns NULL when no memory is available, an optional callback will be called, and the library will then call <b>abort</b>().</p>
<p><b>ne_oom_callback</b> registers a callback which will be invoked if an out of memory error is detected.</p> <h2>NOTES</h2>
<p>If the operating system uses optimistic memory allocation, the C library memory allocation routines will not return NULL, so it is not possible to gracefully handle memory allocation failures.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
