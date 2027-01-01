---
title: "file_size_ex(3)"
name: "file_size_ex"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file_size_ex/"
description: "file_size_ex – Returns the size of a file in bytes. Allegro game programming library."
---

<p>file_size_ex – Returns the size of a file in bytes. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
uint64_t file_size_ex(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the size of a file, in bytes. If the file does not exist or an error occurs, it will return zero and store the system error code in errno.</p>
 <h2>SEE ALSO</h2>
<p><b>file_exists</b>(3alleg4), <b>file_time</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
