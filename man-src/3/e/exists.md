---

title: "exists(3)"
name: "exists"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exists/"
description: "exists – Shortcut version of file_exists() for normal files. Allegro game programming library."
---

<p>exists – Shortcut version of file_exists() for normal files. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int exists(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Shortcut version of file_exists(), which checks for normal files, which may have the archive or read-only bits set, but are not hidden, directories, system files, etc.</p> <h2>RETURN VALUE</h2>
<p>Returns non-zero if the file exists, or zero if it doesn't.</p>
 <h2>SEE ALSO</h2>
<p><b>file_exists</b>(3alleg4), <b>file_size_ex</b>(3alleg4), <b>file_time</b>(3alleg4)</p>
