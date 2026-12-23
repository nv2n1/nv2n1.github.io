---
title: "EOF(3)"
name: "eof"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eof/"
description: "EOF – end of file or error indicator"
---

<p>EOF – end of file or error indicator</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#define EOF  /* ... */</code></pre><h2>DESCRIPTION</h2>
<p><b>EOF</b> represents the end of an input file, or an error indication. It is a negative value, of type <i>int</i>.</p>
<p><b>EOF</b> is not a character (it can't be represented by <i>unsigned char</i>). It is instead a sentinel value outside of the valid range for valid characters.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-1988.</p> <h2>CAVEATS</h2>
<p>Programs can't pass this value to an output function to &quot;write&quot; the end of a file. That would likely result in undefined behavior. Instead, closing the writing stream or file descriptor that refers to such file is the way to signal the end of that file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-feof/">feof</a></b>(3), <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3)</p>
