---
title: "file_time(3)"
name: "file_time"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file_time/"
description: "file_time – Returns the modification time of a file. Allegro game programming library."
---

<p>file_time – Returns the modification time of a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
time_t file_time(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the modification time (number of seconds since 00:00:00 GMT 1/1/1970) of a file. If the file does not exist or an error occurs, it will return zero and store the system error code in errno.</p>
 <h2>SEE ALSO</h2>
<p><b>file_exists</b>(3alleg4), <b>file_size_ex</b>(3alleg4)</p>
