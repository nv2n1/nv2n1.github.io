---
title: "NULL(3)"
name: "null"
section: "3"
letter: "n"
url: "/docs/linux/man/3-null/"
description: "NULL – null pointer constant"
---

<p>NULL – null pointer constant</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#define NULL  ((void *) 0)</code></pre><h2>DESCRIPTION</h2>
<p><b>NULL</b> represents a null pointer constant, that is, a pointer that does not point to anything.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-1988.</p> <h2>NOTES</h2>
<p>The following headers also provide <b>NULL</b>: <i>&lt;locale.h&gt;</i>, <i>&lt;stdio.h&gt;</i>, <i>&lt;stdlib.h&gt;</i>, <i>&lt;string.h&gt;</i>, <i>&lt;time.h&gt;</i>, <i>&lt;unistd.h&gt;</i>, and <i>&lt;wchar.h&gt;</i>.</p> <h2>CAVEATS</h2>
<p>It is undefined behavior to dereference a null pointer, and that usually causes a segmentation fault in practice.</p>
<p>It is also undefined behavior to perform pointer arithmetic on it.</p>
<p><i>NULL - NULL</i> is undefined behavior, according to ISO C, but is defined to be 0 in C++.</p>
<p>To avoid confusing human readers of the code, do not compare pointer variables to <b>0</b>, and do not assign <b>0</b> to them. Instead, always use <b>NULL</b>.</p>
<p><b>NULL</b> shouldn't be confused with <b>NUL</b>, which is an <b><a href="/docs/linux/man/7-ascii/">ascii</a></b>(7) character, represented in C as <b>'\0'</b>.</p> <h2>BUGS</h2>
<p>When it is necessary to set a pointer variable to a null pointer, it is not enough to use <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3) to zero the pointer (this is usually done when zeroing a struct that contains pointers), since ISO C and POSIX don't guarantee that a bit pattern of all 0s represent a null pointer. See the EXAMPLES section in <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3) for an example program that does this correctly.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-void/">void</a></b>(3type)</p>
