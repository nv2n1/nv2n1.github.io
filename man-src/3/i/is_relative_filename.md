---

title: "is_relative_filename(3)"
name: "is_relative_filename"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_relative_filename/"
description: "is_relative_filename – Returns TRUE if the filename is relative. Allegro game programming library."
---

<p>is_relative_filename – Returns TRUE if the filename is relative. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int is_relative_filename(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Returns TRUE if the filename is relative or FALSE if it is absolute. Note that an absolute filename under DOS (with a device separator) will be considered as relative under Unix, because there absolute paths always start with a slash.</p>
 <h2>SEE ALSO</h2>
<p><b>make_absolute_filename</b>(3alleg4), <b>make_relative_filename</b>(3alleg4)</p>
