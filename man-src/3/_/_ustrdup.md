---
title: "_ustrdup(3)"
name: "_ustrdup"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_ustrdup/"
description: "_ustrdup – Duplicates a string with a custom memory allocator. Allegro game programming library."
---

<p>_ustrdup – Duplicates a string with a custom memory allocator. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *_ustrdup(const char *src, void* (*malloc_func)(size_t))</code></pre><h2>DESCRIPTION</h2>
<p>Does the same as ustrdup(), but allows the user to specify a custom memory allocator function.</p>
 <h2>SEE ALSO</h2>
<p><b>ustrdup</b>(3alleg4), <b>uconvert</b>(3alleg4), <b>ustrsize</b>(3alleg4), <b>ustrsizez</b>(3alleg4)</p>
