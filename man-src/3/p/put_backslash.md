---
title: "put_backslash(3)"
name: "put_backslash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-put_backslash/"
description: "put_backslash – Puts a path separator at the end of a path if needed. Allegro game programming library."
---

<p>put_backslash – Puts a path separator at the end of a path if needed. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void put_backslash(char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>If the last character of the filename is not a `\', `/', `#' or a device separator (ie. `:' under DOS), this routine will concatenate either a `\' or `/' on to it (depending on the platform). Note: ignore the function name, it's out of date.</p>
 <h2>SEE ALSO</h2>
<p><b>get_extension</b>(3alleg4), <b>get_filename</b>(3alleg4)</p>
