---

title: "getc(3)"
name: "getc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getc/"
description: "getc – get character from stream"
---

<p>getc – get character from stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int getc(FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p><b>getc</b>() is equivalent to <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3), except for the BUGS (see below).</p>
<p>Use <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3) instead.</p> <h2>STANDARDS</h2>
<p>C23, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>BUGS</h2> <h3>Multiple evaluation</h3>
<p>It may be implemented as a macro, and it may evaluate <i>stream</i> more than once.</p> <h3>Name</h3>
<p>The name is inconsistent. It is often confused with <b><a href="/docs/linux/man/3-getchar/">getchar</a></b>(3), as normally <i>&lt;stdio.h&gt;</i> functions without the &quot;f&quot; prefix in their name are variants that use <i>stdin</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3)</p>
